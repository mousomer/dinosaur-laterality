"""Reproduce the second literature batch. Original raw and derived records stay separate."""
import csv
from decimal import Decimal
from build_seed import ROOT, FIELDS, add, rows

BASE_COUNT = len(rows)
P = ("preservation_unreviewed",)

def batch(source, specimen, taxon, group, locator, items, *, region="skull", flags=P, exclude=False, notes="", unit="mm"):
    for structure, metric, l, r in items:
        add(source, locator, specimen, taxon, group, region, structure, metric, l, r,
            flags=flags, notes=notes, exclude=exclude, unit=unit)

# Direct endocranial measurements: only these two Falcarius entries give both sides.
for specimen, l, r in [("UMNH VP 15000","12.85","13.79"),("UMNH VP 15001","13.80","11.92")]:
    batch("lautenschlager2012",specimen,"Falcarius utahensis","Theropoda","Table 1",
          [("cochlear duct","length",l,r)],region="braincase",
          notes="CT-segmented endosseous labyrinth; both sides reconstructed; author reports generally symmetric labyrinths. Review completeness of duct endpoints.")

# Sarmientosaurus: same specimen as seed, not another independent individual.
for structure,metric,l,r in [
    ("orbit","rostrocaudal length",88,94),("orbit","dorsoventral height",150,157),
    ("supratemporal fenestra","mediolateral width",70,78),("supratemporal fenestra","rostrocaudal length",25,31),
    ("premaxilla","alveolar margin rostrocaudal length",70,80),("maxilla","alveolar margin rostrocaudal length",170,180),
    ("lacrimal","maximum length",76,93),("frontal","orbital sector rostrocaudal length",38,35),
    ("parietal","mediolateral width",108,117),("parietal crest","length",65,77),
    ("mandible","rostrocaudal length in dorsal view","283*",355),("mandible","rostrocaudal length along curve","300*",390),
    ("mandible","maximum dorsoventral height at adductor fossa","62*",81),
    ("mandible","minimum dorsoventral height at alveolus 11",52,48),
    ("dentary","alveolar margin rostrocaudal length",190,191),("mandibular symphysis","dorsoventral height",46,43)]:
    flags=("reported_compression",)+(("incomplete",) if "*" in str(l) else ())
    batch("martinez2016","MDT-PV 2","Sarmientosaurus musacchioi","Sauropoda","Table 1",
          [(structure,metric,l,r)],flags=flags,exclude=True,
          notes="Cranium deformed; right generally better preserved. Conservative exclusion until region-specific preservation review. Asterisk identifies incomplete measurement.")

# Two separate Styracosaurus individuals; same trait names where genuinely comparable.
brown=[
    ("rostral to orbit","length",540,530),("rostral to epijugal","length",710,660),
    ("postorbital horncore","length",51,53),("postorbital horncore","anteroposterior length",70,70),
    ("postorbital horncore","mediolateral width",40,37),("orbit","length",112,108),
    ("orbit","height",103,98),("orbit","maximum diameter",120,126),("jugal","minimum width",101,100),
    ("squamosal","caudal length",310,300),("squamosal","caudal depth",270,270)]
batch("brown2020","TMP 2009.080.0001","Styracosaurus albertensis","Ceratopsia","Table 1",brown,
      notes="Subadult; table abbreviates catalog number as TMP 2009.080.001; prose supplies full number. Review ontogeny and preservation.")
holmes=[
    ("rostral to orbit","length",645,610),("postorbital horncore","length",68,67),
    ("postorbital horncore","anteroposterior length",64,60),("postorbital horncore","mediolateral width",75,82),
    ("orbit","length",121,117)]
batch("holmes2020","UALVP 55900","Styracosaurus albertensis","Ceratopsia","Table 1",holmes,
      notes="Adult skull with abnormal left squamosal; anterior skull measurements pending region-specific preservation and pathology review.")
batch("holmes2020","UALVP 55900","Styracosaurus albertensis","Ceratopsia","Table 1",
      [("supratemporal fenestra to parietal fontanelle","length from anterior margin",261,294),
       ("parietal","minimum half width",370,400),("parietal","half width to P4 tip",310,420),
       ("parietal","half width to P6 tip",455,550),("parietal","half width to P5/P6 notch",370,395)],
      flags=("reported_pathology","ambiguous_position"),exclude=True,
      notes="Abnormal frill and extra left epiparietal; correspondence or pathology may confound dimensions.")
# Table and prose conflict for some frill ornament lengths; retain literal table data,
# exclude, and never pair missing positions or the transitional S5 with a normal S5.
for structure,pos,ls,rs in [
    ("episquamosal","S1",(29,78,48),(20,45,None)),("episquamosal","S3",(37,44,23),(26,34,None)),
    ("episquamosal","S4",(51,52,38),(27,31,23)),
    ("epiparietal","P1",(103,76,30),(71,75,28)),("epiparietal","P2",(88,71,41),(61,68,23)),
    ("epiparietal","P3",(208,80,52),("142+",98,60)),("epiparietal","P4",(287,71,60),(192,104,56)),
    ("epiparietal","P5",(299,92,None),(252,86,62)),("epiparietal","P6",(195,73,58),("40+",67,45)),
    ("epiparietal","P7",(89,70,46),(53,69,24))]:
    for metric,l,r in zip(("length","width","thickness"),ls,rs):
        if l is None or r is None: continue
        flags=("reported_pathology","ambiguous_position")
        if "+" in str(r): flags+=("preserved_length",)
        if pos in {"P3","P4"} and metric=="length": flags+=("source_side_conflict",)
        add("holmes2020","Table 1","UALVP 55900","Styracosaurus albertensis","Ceratopsia","skull",
            structure,metric,l,r,position=pos,flags=flags,exclude=True,
            notes="Literal table sides; frill abnormality and uncertain serial correspondence. Prose and table conflict on some length comparisons; + means incomplete.")

# Tapuiasaurus: table is R THEN L, cm; skull compressed/sheared.
for structure,metric,r,l in [
    ("skull","length parallel to tooth row","44.1","39.8"),("quadrate to premaxilla","length","33.4","28.9"),
    ("quadrate to squamosal","length","16.8","13.6"),("squamosal to nasal","length","13.1","12.7"),
    ("nasal to premaxilla","length","37.8","36.1"),("squamosal to premaxilla","length","43.5","38.1"),
    ("dentigerous upper jaw","length along curve","15.3","13.1"),("orbit","greatest diameter","14.9","12.6"),
    ("orbit","least diameter","8.2","5.9"),("antorbital fenestra","greatest diameter","12.0","13.0"),
    ("antorbital fenestra","least diameter","5.6","3.8"),("lateral temporal fenestra","greatest diameter","12.7","10.2"),
    ("lateral temporal fenestra","least diameter","1.9","1.1"),("preantorbital fenestra","greatest diameter","5.7","5.8"),
    ("articular to dentary","length","32.2","27.5"),("dentary symphysis","greatest depth","4.4","4.6"),
    ("dentary","least depth","3.7","3.3"),("dentary","greatest posterior depth","6.3","6.2"),
    ("surangular-angular","greatest depth","7.0","5.9"),("dentigerous lower jaw","length along curve","11.9","12.2")]:
    batch("wilson2016","MZSP-PV 807","Tapuiasaurus macedoi","Sauropoda","Table 2",[(structure,metric,l,r)],
          unit="cm",flags=("reported_compression",),exclude=True,
          notes="Table orders RIGHT then LEFT; severe skull deformation. Converted cm to mm.")

# Kunbarrasaurus: right lateral skull is crushed, all of these are QC-only.
# Ambiguous continuation row omitted; columns in original left/right order.
for structure,aspect,axis,l,r in [
    ("exoccipital","caudal","lateral","71.54","68.95"),("exoccipital","caudal","dorsoventral","52.29","54.29"),
    ("frontal","dorsal","rostrocaudal","67.85","65.87"),("frontal","dorsal","lateral","49.99","48.39"),
    ("nasal","dorsal","rostrocaudal","120.25","113.27"),("nasal","dorsal","lateral","43.36","43.41"),
    ("nasal","lateral","rostrocaudal","78.15","53.93"),("nasal","lateral","dorsoventral","44.26","58.52"),
    ("parietal","rostral","lateral","43.36","43.41"),("parietal","rostral","dorsoventral","49.85","60.22"),
    ("parietal","caudal","lateral","47.87","45.00"),("parietal","caudal","dorsoventral","30.44","30.25"),
    ("prefrontal","dorsal","rostrocaudal","74.67","76.55"),("prefrontal","dorsal","lateral","41.52","42.42"),
    ("premaxilla","lateral","rostrocaudal","59.14","34.50"),("premaxilla","lateral","dorsoventral","53.50","45.33"),
    ("postorbital","dorsal","rostrocaudal","59.39","56.51"),("postorbital","dorsal","lateral","63.85","65.11"),
    ("postorbital","lateral","rostrocaudal","66.47","60.21"),("pterygoid","ventral","rostrocaudal","46.89","50.63"),
    ("pterygoid","ventral","lateral","46.75","35.12"),("pterygoid rostral process","ventral","rostrocaudal","47.61","61.01"),
    ("pterygoid rostral process","ventral","lateral","15.61","19.11"),("quadrate","ventral","rostrocaudal","11.48","90.00"),
    ("quadrate","ventral","lateral","40.52","26.46"),("squamosal","dorsal","rostrocaudal","13.79","15.91"),
    ("squamosal","dorsal","lateral","40.19","43.48"),("squamosal","caudal","lateral","35.37","35.75"),
    ("squamosal","caudal","dorsoventral","26.41","28.30"),("supraorbital","dorsal","rostrocaudal","57.91","51.42"),
    ("supraorbital","dorsal","lateral","33.65","34.05"),("supraorbital","lateral","rostrocaudal","58.92","60.46"),
    ("supraorbital","lateral","lateral","27.28","24.51")]:
    batch("leahey2015","QM F18101","Kunbarrasaurus ieversi","Ankylosauria","Appendix 1",
          [(structure,f"{axis} dimension in {aspect} aspect",l,r)],region="braincase" if structure=="exoccipital" else "skull",
          flags=("reported_compression",),exclude=True,
          notes="Source reports crushing of the entire right lateral side; exoccipital damage also described. Retain printed values for QC only.")

for structure,metric,l,r in [
    ("postorbital","maximum anteroposterior length","72*",81),("postorbital","maximum dorsoventral height",117,123),
    ("squamosal","maximum anteroposterior length","50*","52*"),("squamosal","maximum dorsoventral height","96*","96*"),
    ("quadratojugal","maximum anteroposterior length",149,"135*"),("quadratojugal","maximum dorsoventral height","80*","76*")]:
    bad="*" in str(l)+str(r)
    batch("mannion2023","AODF 0906","Diamantinasaurus matildae","Sauropoda","Table 1",[(structure,metric,l,r)],
          flags=("incomplete",) if bad else P,exclude=bad,
          notes="Asterisks mark incomplete or distorted dimensions; nonstarred pair still requires preservation review.")

# Smith et al. Appendix A: exact specimen + L/R + position; bold estimates flagged
# from visual examination of the two relevant original PDF pages.
for taxon,specimen,pos,page,ls,rs,estimated in [
    ("Ceratosaurus","UMNHVP7819","pm01",722,("25.86","14.79","31.63","41.28"),("20.26","14.31","38.69","41.36"),{2,3}),
    ("Ceratosaurus","UMNHVP7819","pm03",722,("24.04","14.88","41.66","48.60"),("22.64","13.90","39.65","48.11"),set()),
    ("Indosuchus","AMNH 1753","pm02",722,("17.30","12.99","26.90","28.50"),("15.99","11.96","31.86","32.01"),{0,1,2,3}),
    ("Majungatholus","FMNHPR2100","d15",722,("11.72","6.29","16.19","21.48"),("11.26","5.79","18.73","22.49"),set()),
    ("Acrocanthosaurus","NCSM 14345","d05",724,("30.60","18.75","60.48","68.81"),("28.98","16.54","68.15","72.16"),{0,3})]:
    for index,(metric,l,r) in enumerate(zip(("crown base length","crown base width","crown height","apical length"),ls,rs)):
        flags=P+("tooth_stage_unreviewed",)
        if index in estimated: flags+=("reconstructed_or_estimated",)
        add("smith2005dental",f"Appendix A p. {page}",specimen,taxon,"Theropoda","dentition",
            "tooth crown",metric,l,r,position=pos,flags=flags,exclude=index in estimated,
            notes="Source genus and specimen spelling retained. Explicit individual sides only; composite rows omitted. Bold regression estimates excluded; eruption, wear and replacement stage unreviewed.")

# Dakotadon: published means of three readings; parentheses = greatest width,
# otherwise width at occlusal surface. Star denotes exposed height only.
for element,pos,lh,rh,lw,rw in [
    ("maxillary tooth","2","7.04","8.73","10.74","13.08"),("maxillary tooth","3","10.53","19.19","11.30","11.61"),
    ("maxillary tooth","6","24.20","24.61","13.83","13.18"),("maxillary tooth","7","24.8","27.21","13.17","14.66"),
    ("dentary tooth","4",None,"24.95","(25.52)","(21.31)"),("dentary tooth","5","21.15","17.26","23.35","16.09"),
    ("dentary tooth","6","31.40*","22.15","(25.92)","(23.62)"),("dentary tooth","7","18.62","12.43","22.83","20.98"),
    ("dentary tooth","8","36.24","29.86","(24.97)","(21.60)"),("dentary tooth","9","14.14","10.27","19.98","10.67")]:
    for metric,l,r in [("crown height",lh,rh),("maximum crown width" if lw.startswith("(") else "preserved width at occlusal surface",lw,rw)]:
        if l is None or r is None: continue
        bad="*" in l+r
        add("boyd2015","Table 1","SDSM 8656","Dakotadon lakotaensis","Ornithopoda","dentition",
            element,metric,l,r,position=pos,flags=P+("tooth_stage_unreviewed",)+(("incomplete",) if bad else ()),exclude=bad,
            notes="Published means of three independent caliper readings; raw repeats not published. Parentheses denote maximum width; star denotes exposed height only.")

# Malawisaurus: raw side-specific observations and derived means kept in separate tables.
# Row alignment in the source is NOT assumed to correlate readings across sides.
REPEATS = {
    "rostral": (["15.18","14.19","16.75","14.13","16.25"],["16.02","15.58","14.85","15.68","14.99"]),
    "caudal": (["11.46","11.05","11.03","12.36","11.11"],["11.09","11.16","12.32","11.01","11.20"]),
    "lateral": (["8.35","9.35","10.20","9.40","8.99"],["8.36","10.10","10.07","9.35","9.32"])}
RAW_FIELDS = ["source_id","source_locator","specimen_id","taxon","structure","side","reading_index","value_mm","verification"]
DERIVED_FIELDS = ["source_id","source_locator","specimen_id","taxon","structure","metric","left_mm","right_mm","n_left","n_right","qc_status","verification"]
raw, derived = [], []
for canal, (ls,rs) in REPEATS.items():
    for side,values in [("left",ls),("right",rs)]:
        for i,v in enumerate(values,1):
            raw.append(dict(zip(RAW_FIELDS,["malawisaurus2019","Table 2","Mal-202-1","Malawisaurus dixeyi",canal+" semicircular canal",side,i,v,"single_transcription"])))
    means = [str(sum(map(Decimal,v))/len(v)) for v in (ls,rs)]
    derived.append(dict(zip(DERIVED_FIELDS,["malawisaurus2019","Table 2","Mal-202-1","Malawisaurus dixeyi",canal+" semicircular canal","arithmetic mean diameter (derived)",*means,len(ls),len(rs),"pending_review","single_transcription"])))

def write(filename, fields, records):
    with (ROOT/"data"/filename).open("w",newline="",encoding="utf-8") as f:
        writer=csv.DictWriter(f,fieldnames=fields,lineterminator="\n")
        writer.writeheader()
        writer.writerows(records)

if __name__=="__main__":
    write("bilateral_pairs.csv", FIELDS, rows)
    write("braincase_replicates.csv",RAW_FIELDS,raw)
    write("derived_braincase_pairs.csv",DERIVED_FIELDS,derived)
    print(f"{BASE_COUNT} seed + {len(rows)-BASE_COUNT} new direct published pairs; {len(raw)} raw readings; {len(derived)} derived pairs")
