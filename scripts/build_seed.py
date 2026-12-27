"""Reproducibly transcribe the first literature batch; no inferred missing sides."""
import csv
from pathlib import Path
import re
from decimal import Decimal

ROOT = Path(__file__).resolve().parents[1]
FIELDS = ["record_id","source_id","source_locator","specimen_id","taxon","group","region","structure","position","metric","left_raw","right_raw","original_unit","left","right","unit","flags","qc_status","verification","notes"]
rows = []

def add(source, loc, specimen, taxon, group, region, structure, metric, l, r, *, position="", unit="mm", flags=(), notes="", exclude=False):
    l, r = str(l), str(r)
    def value(s):
        m = re.search(r"\d+(?:\.\d+)?", s)
        if not m:
            raise ValueError(f"No numeric value: {s}")
        v = Decimal(m.group())
        return str(v * 10 if unit == "cm" else v)
    key = f"{source}:{specimen}:{loc}:{structure}:{position}:{metric}"
    rows.append(dict(zip(FIELDS, [key,source,loc,specimen,taxon,group,region,structure,position,metric,l,r,unit,value(l),value(r),"mm" if unit=="cm" else unit,";".join(flags),"excluded" if exclude else "pending_review","single_transcription",notes])))

# Camarasaurus paper: Table 1 orders columns RIGHT then LEFT. Do not copy
# duplicated Table 4 entries for SMA 0002. * = photograph-derived.
S="tschopp2015"; SP="SMA 0002"; T="Camarasaurus sp."; G="Sauropoda"
def cam(struct,metric,r,l,position="",loc="Table 1",specimen=SP,taxon=T, extra=()):
    flags=("preservation_unreviewed", "mixed_measurement_method") + tuple(extra)
    if "*" in str(l)+str(r): flags+=("photo_derived",)
    add(S,loc,specimen,taxon,G,"limb",struct,metric,l,r,position=position,flags=flags,notes="Source orders right then left; * denotes photo-derived value in Table 1.")
# All positive, explicitly paired dimensions in Table 1, including symmetric pairs.
cam('radius','greatest length','464','434','')
cam('tibia','greatest length','604','615','')
cam('medial carpal','greatest length','47','63','')
cam('medial carpal','greatest transverse width','125','144','')
cam('lateral carpal','greatest length','38','42','')
cam('lateral carpal','greatest transverse width','68','86','')
cam('astragalus','greatest length','103','95','')
cam('astragalus','greatest transverse width','201','158','')
cam('calcaneum','greatest length','34','31','')
cam('calcaneum','greatest transverse width','59','57','')
cam('metacarpal','greatest length','204','196','I')
cam('metacarpal','proximal transverse width','48','104','I')
cam('metacarpal','distal transverse width','62','80','I')
cam('metacarpal','distal height','57','39','I')
cam('metacarpal','greatest length','266','236','II')
cam('metacarpal','distal transverse width','72','71','II')
cam('metacarpal','distal height','45','39','II')
cam('metacarpal','greatest length','255','228','III')
cam('metacarpal','distal transverse width','72','45','III')
cam('metacarpal','distal height','39','64','III')
cam('metacarpal','greatest length','236','225','IV')
cam('metacarpal','distal transverse width','70','72','IV')
cam('metacarpal','distal height','38','41','IV')
cam('metacarpal','greatest length','208','193','V')
cam('metacarpal','proximal height','25','28','V')
cam('metacarpal','distal transverse width','66','72','V')
cam('metacarpal','distal height','47','45','V')
cam('metacarpal','minimum transverse width','39','41','V')
cam('metatarsal','distal transverse width','79','85','I')
cam('metatarsal','greatest length','134','140','II')
cam('metatarsal','proximal transverse width','84','72','II')
cam('metatarsal','distal transverse width','*75','85','II')
cam('metatarsal','minimum transverse width','51','56','II')
cam('metatarsal','greatest length','133','145','III')
cam('metatarsal','proximal transverse width','63','67','III')
cam('metatarsal','distal transverse width','74','75','III')
cam('metatarsal','minimum transverse width','35','36','III')
cam('metatarsal','greatest length','*112','140','IV')
cam('metatarsal','proximal transverse width','*92','76','IV')
cam('metatarsal','distal transverse width','*69','63','IV')
cam('metatarsal','minimum transverse width','*38','34','IV')
cam('metatarsal','greatest length','*108','107','V')
cam('metatarsal','proximal transverse width','*103','110','V')
cam('metatarsal','distal transverse width','*52','50','V')
cam('metatarsal','minimum transverse width','*47','47','V')
cam('manual phalanx','greatest length','59','55','I-1')
cam('manual phalanx','proximal height','46','49','I-1')
cam('manual phalanx','distal height','48','55','I-1')
cam('manual phalanx','greatest length','117','125','I-2')
cam('manual phalanx','proximal transverse width','49','30','I-2')
cam('manual phalanx','proximal height','56','65','I-2')
cam('manual phalanx','greatest proximodistal distance','121','136','I-2')
cam('manual phalanx','greatest length','51','51','II-1')
cam('manual phalanx','proximal transverse width','57','78','II-1')
cam('manual phalanx','distal transverse width','69','83','II-1')
cam('manual phalanx','distal height','40','31','II-1')
cam('manual phalanx','minimum transverse width','54','56','II-1')
cam('manual phalanx','greatest length','11','13','II-2')
cam('manual phalanx','proximal transverse width','33','31','II-2')
cam('manual phalanx','proximal height','26','16','II-2')
cam('manual phalanx','greatest length','44','40','III-1')
cam('manual phalanx','proximal transverse width','61','63','III-1')
cam('manual phalanx','distal transverse width','70','71','III-1')
cam('manual phalanx','distal height','23','32','III-1')
cam('manual phalanx','minimum transverse width','56','58','III-1')
cam('manual phalanx','greatest length','43','45','IV-1')
cam('manual phalanx','proximal transverse width','64','70','IV-1')
cam('manual phalanx','distal transverse width','66','75','IV-1')
cam('manual phalanx','distal height','31','24','IV-1')
cam('manual phalanx','minimum transverse width','57','61','IV-1')
cam('manual phalanx','greatest length','47','39','V-1')
cam('manual phalanx','proximal transverse width','59','63','V-1')
cam('manual phalanx','proximal height','27','39','V-1')
cam('manual phalanx','distal transverse width','49','48','V-1')
cam('manual phalanx','distal height','24','25','V-1')
cam('manual phalanx','minimum transverse width','46','48','V-1')
cam('pedal phalanx','greatest length','*40','45','I-1')
cam('pedal phalanx','proximal transverse width','*69','62','I-1')
cam('pedal phalanx','distal transverse width','*73','50','I-1')
cam('pedal phalanx','distal height','*54','45','I-1')
cam('pedal phalanx','greatest length','140','144','I-2')
cam('pedal phalanx','proximal transverse width','42','54','I-2')
cam('pedal phalanx','greatest length','*50','56','II-1')
cam('pedal phalanx','proximal transverse width','*71','72','II-1')
cam('pedal phalanx','proximal height','*46','46','II-1')
cam('pedal phalanx','distal transverse width','69','60','II-1')
cam('pedal phalanx','distal height','*49','35','II-1')
cam('pedal phalanx','minimum transverse width','58','57','II-1')
cam('pedal phalanx','minimum height','*34','27','II-1')
cam('pedal phalanx','greatest length','*22','29','II-2')
cam('pedal phalanx','proximal transverse width','*59','55','II-2')
cam('pedal phalanx','distal transverse width','*51','44','II-2')
cam('pedal phalanx','greatest length','130','120','II-3')
cam('pedal phalanx','proximal transverse width','26','24','II-3')
cam('pedal phalanx','proximal height','64','63','II-3')
cam('pedal phalanx','greatest length','*52','54','III-1')
cam('pedal phalanx','proximal transverse width','*63','65','III-1')
cam('pedal phalanx','proximal height','*37','38','III-1')
cam('pedal phalanx','distal transverse width','*53','63','III-1')
cam('pedal phalanx','minimum transverse width','*45','55','III-1')
cam('pedal phalanx','greatest length','*31','31','III-2')
cam('pedal phalanx','proximal transverse width','*49','55','III-2')
cam('pedal phalanx','greatest length','*13','17','III-3')
cam('pedal phalanx','proximal transverse width','*38','36','III-3')
cam('pedal phalanx','greatest length','99','100','III-4')
cam('pedal phalanx','greatest length','*35','48','IV-1')
cam('pedal phalanx','proximal transverse width','*66','58','IV-1')
cam('pedal phalanx','distal transverse width','*60','61','IV-1')
cam('pedal phalanx','minimum transverse width','*41','46','IV-1')
# Additional specimens, paired rows in Table 4; same side order.
for pos,r,l in [("I",107,104),("III",135,134),("IV",120,122),("V",109,107)]:
    cam("metacarpal","greatest length",r,l,pos,"Table 4","CM 11338",extra=("secondary_table",))
cam("metatarsal","greatest length",70,70,"I","Table 4","CM 11338",extra=("secondary_table",))
cam("metatarsal","greatest length",204,208,"IV","Table 4","GMNH-PV 101",extra=("secondary_table",))
for pos,r,l in [("I",295,290),("II",280,290)]:
    cam("metacarpal","greatest length",r,l,pos,"Table 4","ZPAL MgD-I/48","Opisthocoelicaudia skarzynskii",extra=("secondary_table",))

# Rahonavis Table 7–9: left/right order. Avialan vs non-avialan affinity
# remains disputed; keep a distinct paravian group rather than force coding.
S="forster2020"; SP="UA 8656"; T="Rahonavis ostromi"; G="Paraves (placement uncertain)"
def rah(loc,structure,metric,l,r,pos="",extra=()):
    add(S,loc,SP,T,G,"pelvis" if loc=="Table 7" else "limb",structure,metric,l,r,position=pos,flags=("preservation_unreviewed",)+tuple(extra),notes="Same holotype; Table 7 right ilium described as slightly damaged." if loc=="Table 7" else "Paired measurements of holotype only.")
for m,l,r in [("total length",67.1,66.5),("pubic peduncle length",14.1,14.1),("preacetabular process length",38.3,39.3),("postacetabular process length",18.2,18.5),("acetabulum length (CC)",10.6,10.8),("acetabulum width",3.8,3.8),("maximum preacetabular depth",11.8,12.4),("maximum postacetabular depth",9.9,9.1),("depth over acetabulum",10.6,11.0),("pubic peduncle depth",15.0,16.2),("depth at ischial articulation",13.4,13.1),("cuppedicus fossa width",5.7,6.3),("brevis shelf width",3.4,3.5)]:
    rah("Table 7","ilium",m,l,r,extra=("reported_damage",))
rah("Table 7","pubis","minimum shaft length (CC)",3.4,3.9)
for m,l,r in [("total length",87.6,86.9),("proximal width (CC)",8.9,9.6),("proximal width (ML)",14.2,13.6),("distal width (CC)",8.6,8.9),("distal width (ML)",11.2,11.3),("minimum circumference",18.3,18.3),("minimum shaft diameter (ML)",5.3,5.4),("minimum shaft diameter (CC)",5.3,5.5)]:
    rah("Table 8","femur",m,l,r)
for m,l,r in [("distal width (CC)",3.6,3.8),("distal width (ML)",10.2,9.8),("minimum shaft diameter (ML)",5.2,5.0),("minimum shaft diameter (CC)",4.2,4.3)]:
    rah("Table 8","tibia",m,l,r)
for p, values in {"II":[(44.8,43.9),(3.7,3.8),(5.5,5.5),(4.9,5.3),(4.1,3.9)],"III":[(47.8,47.6),(3.7,3.7),(5.0,5.4),(4.6,4.7),(4.6,4.5)],"IV":[(44.8,43.1),None,(4.4,4.5),(4.0,4.0),(5.2,5.1)]}.items():
    for m,pair in zip(["total length","proximal width (ML)","proximal height (DP)","distal width (ML)","distal height (DP)"],values):
        if pair: rah("Table 9","metatarsal",m,*pair,p)

# Spiclypeus Table 1 and 2. Known specimen-level pathology and distortion:
# record rather than discard; quarantine from primary analyses.
S="mallon2016"; SP="CMN 57081"; T="Spiclypeus shipporum"; G="Ceratopsia"
def spi(loc,st,m,l,r,pos="",unit="mm",extra=()):
    flags=("reported_pathology","reported_damage")+tuple(extra)
    if "*" in str(l)+str(r): flags+=("reconstructed_or_estimated",)
    add(S,loc,SP,T,G,"skull",st,m,l,r,position=pos,unit=unit,flags=flags,exclude=True,notes="Table 1/Fig 1 identify CMN 57081; some prose uses 58071. Right horn tip missing; left postorbital compressed; left squamosal pathological.")
for no,st,m,l,r in [
("1","postorbital horncore","straight length",228,246),("2","postorbital horncore","curved length",231,242),("3","postorbital horncore","base AP length",102,104),("4","postorbital horncore","base ML width",88,92),("5","postorbital horncore","base circumference",325,319),
("10","skull","rostral-orbit distance","709*","691*"),("11","skull","naris-orbit distance","196*","181*"),("13","skull","epijugal-orbit surface distance","333*","338*"),("14","skull","temporal fenestra-orbit distance","141*","174*"),
("15","orbit","AP length","94*","84*"),("16","orbit","DV height","105*","96*"),("17","orbit","maximum diameter","107*","100*"),("18","squamosal","jugal notch-medial margin","215*","218*"),("19","squamosal","anterior episquamosal-medial margin",341,327),("20","skull","rostral-epijugal straight length","867*","852*"),("21","skull","rostral-maxillary row posterior edge","735*","702*"),("25","squamosal","jugal notch to distal end",680,720),("25a","squamosal","maximum length",811,736),("26","skull","jugal notch-parietal fenestra curved","253*","251*"),("27","skull","epijugal-squamosal distance","85*","134*"),("30","parietal fenestra","maximum length","470*","459*"),("31","parietal fenestra","maximum width","243*","254*"),("32","skull","maximum rostral-frill length","1850*","1770*"),("33","frill","jugal notch-EPS apex",905,827),("33a","frill","jugal notch-posterior parietal",771,745),("37","dentary","length to posterior coronoid base",444,459)]:
    spi("Table 1 row "+no,st,m,l,r)
spi("Table 1 row 6","postorbital horncore","angle lateral to sagittal plane",64,66,unit="degree")
spi("Table 1 row 35","episquamosals","number",6,7,unit="count",extra=("source_side_conflict",))
spi("Table 1 row 36","epiparietals","number",3,3,unit="count")
# Table 2 S7 appears left-only while prose says seven on right. Hold all
# positional epiossification rows pending reconciliation of labels.
for p,lh,lw,rh,rw in [("P1",112,67,115,81),("P2",136,140,145,150),("P3",213,190,150,172),("EPS",171,200,200,195),("S1",109,161,131,114),("S2",62,102,109,173),("S3",50,100,68,142),("S4",25,84,41,69),("S5",35,79,34,76),("S6",32,70,64,83)]:
    spi("Table 2","epiossification","base-apex length",lh,rh,p,extra=("source_side_conflict",))
    spi("Table 2","epiossification","basal width",lw,rw,p,extra=("source_side_conflict",))

# Carr 2025/2026, T. rex type specimen. Retain marker semantics:
# * rounded to nearest mm; ~ single reading; + incomplete. Unresolved
# duplicated alveolus 12 width label is not silently assigned to 13.
S="carr2025"; SP="CM 9380"; T="Tyrannosaurus rex"; G="Tyrannosauridae"
def tyr(loc,st,m,l,r,pos="",extra=()):
    flags=("preservation_unreviewed",)+tuple(extra)
    raw=str(l)+str(r)
    if "*" in raw: flags+=("rounded_to_mm",)
    if "~" in raw: flags+=("single_reading",)
    if "+" in raw: flags+=("incomplete",)
    add(S,loc,SP,T,G,"skull",st,m,l,r,position=pos,flags=flags,exclude="incomplete" in flags or "ambiguous_position" in flags,notes="Published values are usually means of three readings; source symbol exceptions retained.")
for m,l,r in [("total height",333.7,332.3),("ventral ramus height below recess",248.3,242.2),("dorsal ramus maximum ML width",98.4,94.2),("pneumatic recess DV height",18.4,15.4),("pneumatic recess RC length",14.8,"17.8~"),("dorsal ramus height above recess",58.8,65.2),("ventral ramus length below dorsal ramus",103.4,104.7),("ventral ramus midheight length",81.8,87.8),("rostral ramus pillar length ahead of recess",67.9,74.4),("rostral ramus accessory fossa length",29.5,45.1),("ventral ramus rostral jugal suture length",61.2,65.9),("ventral ramus caudal jugal suture length",68.1,87.2)]:
    tyr("Table 2","lacrimal",m,l,r)
for m,l,r in [("tooth row RC length",518.4,531),("maximum RC length",832.5,"815+"),("dorsal length",597,605),("maximum DV height","315*","295*")]:
    tyr("Table 5","dentary",m,l,r,extra=("rounded_to_mm",) if m=="tooth row RC length" else ())
for i,(l,r) in enumerate([(95.8,82.9),(167.8,139.6),(195.8,168.4),(198.2,194.5),(188.2,189.6),(174.9,179.7),(165.1,167.5),(158.6,163.9),(165.8,166.3),(170.9,174.1),(192.2,189.3),(211.3,206.5),("240*~",220.5)],1):
    tyr("Table 5","dentary","DV height at alveolus",l,r,str(i))
for i,(l,r) in enumerate([(26.9,38),("45*~",35.4),("43*~",52.6),("55*~",51.7),("45*~",55),("43*~","47*~"),("39*~","43*~"),("36*~","41*~"),("28*~","36*~"),("35*~","35*~"),("26*~","34*~"),("27*~","21*~"),("22*~","15*~")],1):
    tyr("Table 5","dentary alveolus","mesiodistal length",l,r,str(i))
for i,(l,r) in enumerate([(30.1,27.3),(43.7,42.3),("40*~",46.4),("40*~",45.3),("33*~","43*~"),("37*~",36),("35*~","34*~"),("32*~","31*~"),(21.2,27.6),(23.7,"25*~"),("18*",21.3)],1):
    tyr("Table 5","dentary alveolus","labiolingual width",l,r,str(i))
tyr("Table 5 row labelled alveolus 12 (first)","dentary alveolus","labiolingual width","18*~",15.9,"12",("ambiguous_position",))
tyr("Table 5 row labelled alveolus 12 (second)","dentary alveolus","labiolingual width","14.5*~","14*~","12",("ambiguous_position",))
for i,l,r in [(1,57.3,43.2),(2,77.6,78.3),(3,95.4,91),(7,74.9,"73.9~"),(8,70.1,72.3),(9,69.2,68.9),(10,68.7,68.9),(11,65.4,64.5),(12,62.9,63.3),(13,60,61.8)]:
    tyr("Table 5","dentary","LL width at alveolus",l,r,str(i))

# Smith 2005 Table 2: complete bilateral tooth position counts, including
# exact symmetries (not case-control selection).
for specimen,element,l,r in [
("AMNH 5027","premaxilla",4,4),("BHI 3033","premaxilla",4,4),("FMNH PR2081","premaxilla",4,4),
("AMNH 5027","maxilla",12,12),("BHI 3033","maxilla",11,11),("FMNH PR2081","maxilla",12,12),("SDSM 12047","maxilla",12,12),
("AMNH 5027","dentary",14,14),("BHI 3033","dentary",13,13),("CM 9380","dentary",13,13),("FMNH PR2081","dentary",13,14),("LACM 23844","dentary",11,11),("SDSM 12047","dentary",14,"?15")]:
    flags=["preservation_unreviewed"]
    if specimen=="SDSM 12047" and element=="maxilla": flags.append("cross_source_conflict")
    if "?" in str(r): flags.append("uncertain_count")
    add("smith2005counts","Table 2",specimen,"Tyrannosaurus rex","Tyrannosauridae","dentition",element,"tooth position count",l,r,unit="count",flags=flags,exclude=len(flags)>1,notes="Counts of positions, not erupted functional teeth.")
for st,l,r in [("premaxilla",4,4),("maxilla",12,11),("dentary",13,13)]:
    add("martinez2016","Dentition / Table 2","MDT-PV 2","Sarmientosaurus musacchioi","Sauropoda","dentition",st,"tooth position count",l,r,unit="count",flags=("preservation_unreviewed",),notes="Preserved teeth and empty sockets used in published count.")
for sp,t,st,l,r in [("TMP 94.12.602","Gorgosaurus libratus","maxilla",15,14),("GIN 107/1","Tarbosaurus bataar","maxilla",13,12),("SDSM 12047","Tyrannosaurus rex","maxilla",11,12)]:
    conflict=sp=="SDSM 12047"
    add("currie2003","Tooth-count discussion",sp,t,"Tyrannosauridae","dentition",st,"tooth position count",l,r,unit="count",flags=("preservation_unreviewed","cross_source_conflict") if conflict else ("preservation_unreviewed",),exclude=conflict,notes="Side-specific counts stated explicitly; other examples lacking anatomical side were omitted.")
# Specimen explicitly identified as compressed or pathological: negative
# controls. Tibial dimensions not homologously oriented, only length kept.
for st,m,l,r,extra in [("femur","length",88.52,80.94,("reported_damage","reported_compression")),("femur","distal width",14.68,16.24,("reported_damage","reported_compression")),("tibia","length",97.84,98.76,("different_view","reported_obscuration"))]:
    add("pulaosaurus2025","Table 6","IVPP V30936","Pulaosaurus qinglong","Neornithischia","limb",st,m,l,r,flags=extra,exclude=True,notes="Source describes damage/compression or obstruction and differing view of tibiae.")
add("jeholosaurus2025","Results, skull description","YLSNHM 01942","Jeholosaurus shangyuanensis","Neornithischia","skull","orbit","width",1.8,0.8,unit="cm",flags=("reported_compression",),exclude=True,notes="Authors explicitly attribute difference to diagenetic deformation.")
add("plateosaurus2025","Hindlimb description","NMZ 1000001","Plateosaurus trossingensis","Sauropodomorpha","limb","hindlimb","exposed proximodistal length","ca. 188","ca. 192",unit="cm",flags=("approximate","reported_pathology","different_view"),exclude=True,notes="Exposed lengths in a specimen with advanced chronic pathology; not a proxy for original bone length.")

# Early avialan comparator, not pooled as non-avian. * preserved length.
S="neobohaiornis2024"; SP="MHGU-0288"; T="Neobohaiornis lamadongensis"; G="Enantiornithes (Avialae)"
def neo(s,m,l,r,p=""):
    partial="*" in str(l)+str(r)
    add(S,"Table 1",SP,T,G,"limb",s,m,l,r,position=p,flags=("preservation_unreviewed","preserved_length") if partial else ("preservation_unreviewed",),exclude=partial,notes="Slab specimen in dorsal aspect; * preserved dimension rather than necessarily full dimension.")
for s,m,l,r in [("coracoid","length","6.4*","6.8*"),("coracoid","distal width","14.3*","13.7*"),("scapula","length","16.3*","19.0*"),("humerus","length",25.4,25.3),("radius","length",21.5,22.1),("ulna","length",25.7,26),("ilium","length","7.9*","10.2*"),("pubis","length",19.1,19.6),("ischium","length","7.6*","8.4*"),("femur","length",22.2,22.1),("tibiotarsus","length",27.4,27.2),("fibula","length","3.8*","6.7*")]:
    neo(s,m,l,r)
for s,p,l,r in [("metacarpal","II",11.6,12.4),("metacarpal","III",13.1,13.4),("manual phalanx","III-1",3.1,3.3),("metatarsal","I",2.8,2.9),("metatarsal","II",13.2,"11.6*"),("metatarsal","III",14.4,14.4),("metatarsal","IV",14.0,13.6),("pedal phalanx","I-1",4.3,4.5),("pedal phalanx","I-2",4.5,4.0),("pedal phalanx","II-1",3.3,3.5),("pedal phalanx","II-2",4.2,4.3),("pedal phalanx","II-3",4.4,4.3),("pedal phalanx","III-1",4.8,4.9),("pedal phalanx","III-2",4.1,4.0),("pedal phalanx","III-3",4.1,4.1),("pedal phalanx","III-4",4.5,4.4),("pedal phalanx","IV-1",2.5,"2.2*"),("pedal phalanx","IV-2",2.5,2.3),("pedal phalanx","IV-3",2.4,2.3),("pedal phalanx","IV-4",3.4,3.1),("pedal phalanx","IV-5",3.0,3.4)]:
    neo(s,"length",l,r,p)

if __name__ == "__main__":
    path=ROOT/"data"/"bilateral_pairs.csv"
    with path.open("w",newline="",encoding="utf-8") as f:
        writer=csv.DictWriter(f,fieldnames=FIELDS,lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {len(rows)} paired records to {path.relative_to(ROOT)}")
