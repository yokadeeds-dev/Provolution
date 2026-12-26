#!/usr/bin/env python3
"""Erzeugt Tabelle 1 und 2 (aktueller Stand, SEC-J) fuer manuscript/MANUSCRIPT_CONSOLIDATED_v0.2.md
aus canon/data/impact_master.yaml und canon/data/co2_master.yaml.

Aufruf:  python _tools/build_manuscript_tables.py          (nur ausgeben)
         python _tools/build_manuscript_tables.py --apply  (in die Manuskriptdatei einsetzen)
Keine Zahl ist von Hand eingetragen; Namen stammen aus der Legacy-Tabelle bzw. den YAML-Schluesseln.
"""
import re
import sys
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parent.parent
MS = ROOT / "manuscript" / "MANUSCRIPT_CONSOLIDATED_v0.2.md"
START, END = "<!-- CURRENT-TABLES-START -->", "<!-- CURRENT-TABLES-END -->"

sys.stdout.reconfigure(encoding="utf-8")
imp = yaml.safe_load((ROOT / "canon/data/impact_master.yaml").read_text(encoding="utf-8"))
co2 = yaml.safe_load((ROOT / "canon/data/co2_master.yaml").read_text(encoding="utf-8"))
sj = imp["sec_j_scores"]
indiv = {k: v for k, v in sj["individual_calculated"].items() if isinstance(v, dict) and "sec_j" in v}
batch = sj["domain_batch"]
BATCH_KEY = {"A": "A_governance", "E": "E_bildung", "F": "F_technology", "G": "G_monitoring", "H": "H_meta"}
DOM_NAME = {"A": "Governance", "B": "Production", "C": "Energy", "D": "Food & Land", "E": "Education",
            "F": "Technology", "G": "Monitoring", "H": "Meta-Framework", "I": "Mobility",
            "J": "Construction", "K": "Marine & Coastal"}

# Namen aus der Legacy-Tabelle (Draft v0.1) uebernehmen, wo vorhanden
text = MS.read_text(encoding="utf-8")
legacy = {}
for m in re.finditer(r"^\| ([A-K]\d\d) \| ([^|]+?) \|", text, re.M):
    legacy.setdefault(m.group(1), m.group(2).strip())

NAME_EN = {"B11": "Industrial Transformation", "B12": "Sustainable Biomass", "B13": "Local On-Demand Manufacturing", "B14": "Industrial Energy Efficiency", "B15": "Refrigerant Transition",
           "C15": "Building Operation", "D14": "Agroforestry", "D22": "Dietary Shift",
           "I39": "Shift to Public Transport and Cycling", "I40": "Truck and Bus Fuel Efficiency", "I41": "Electric Cars", "I42": "Efficient Shipping", "I43": "Efficient Aviation",
           "D19": "Algae Biorefinery", "D20": "Halting Deforestation", "D21": "Peatland Protection and Rewetting", "I35": "Active Speed Regulation", "I36": "Circular Heavy Commercial Vehicles",
           "K01": "Mangroves", "K02": "Seagrass", "K03": "Kelp", "K04": "Salt Marshes", "F22": "Open Innovation"}

# Kanonische Zaehlung (canon/STATUS.md §3, HEBEL_KATALOG): 56 Hebel A-K + 5 Communities = 61 (seit 2026-12-23 mit B15, I42 und I43, seit 2026-12-22 mit B14, C15, D14, D22, I39, I40, I41).
# Band-4-canonical, aber ohne CO2-Wert in co2_master (HEBEL_KATALOG: "YAML hat ... nicht"):
BAND4_NOT_QUANTIFIED = ["E22", "F24", "F25", "F26"]
# Auto-Integrate-Kandidaten mit eigenen SEC-J-Werten, nicht Teil der 57:
CANDIDATES = ["I35", "I36"]
COMMUNITY_NAMES = {"C-2026-001": "PV water disinfection", "C-2026-003": "Rainwater storage silos",
                   "C-2026-004": "Rainwater floats", "C-2026-007": "Global energy efficiency",
                   "C-2026-008": "Precision fermentation + hemp cascade"}

def find_key(d, key):
    if isinstance(d, dict):
        if key in d:
            return d[key]
        for v in d.values():
            r = find_key(v, key)
            if r is not None:
                return r
    return None

def fmt(v):
    if v is None:  # nicht belegt (DEC_2026-12-21_co2_posten_vorschlag)
        return "?"
    s = f"{v:g}"
    return s.replace("-", "−")

def lever_id(key):
    return key.split("_")[0]

def human(key):
    return " ".join(key.split("_")[1:]).capitalize()

co2_app = {}
INDIRECT = set()
for dom in co2["domains"].values():
    for k, v in dom["apps"].items():
        co2_app[lever_id(k)] = (k, v)
        if not dom.get("zaehlt_in_summe", True):
            INDIRECT.add(lever_id(k))
ids = (set(co2_app) | {lever_id(k) for k in indiv} | set(BAND4_NOT_QUANTIFIED)) - set(CANDIDATES)
ids = sorted(ids, key=lambda x: (x[0], int(x[1:])))

def sec_cell(i):
    for k, v in indiv.items():
        if lever_id(k) == i:
            return "n/c" if v["sec_j"] is None else f"{v['sec_j']:.2f}", v["j"]
    b = batch.get(BATCH_KEY.get(i[0], ""), None)
    if b:
        if b["mean_sec_j"] is None:
            return "n/c", None
        return f"Ø {b['mean_sec_j']:.2f} (batch)", None
    return "n/a", None

rows1 = []
for i in ids:
    key = co2_app.get(i, (None,))[0] or next((k for k in indiv if lever_id(k) == i), i)
    name = NAME_EN.get(i) or legacy.get(i) or human(key)
    s, j = sec_cell(i)
    in_indiv = any(lever_id(k) == i for k in indiv)
    jflag = ("?" if in_indiv else "") if j is None else f"{j:.2f}" + (" ⚠" if j < 0.80 else "")
    c = co2_app.get(i)
    cval = "n/q" if c is None else fmt(c[1]) + (" †" if i in INDIRECT else "")
    rows1.append(f"| {i} | {name} | {DOM_NAME[i[0]]} | {s} | {jflag or '—'} | {cval} |")

com = co2["community_integrations"]
comm_ids = find_key(sj, "communities") or list(com["integrations"])
for cid in comm_ids:
    nm = COMMUNITY_NAMES.get(cid, cid)
    if cid in com["integrations"]:
        c = com["integrations"][cid]
        rows1.append(f"| {cid} | {nm} | Community | {'n/c' if c['sec_community'] is None else format(c['sec_community'], '.2f') + ' (legacy 3-axis)'} | — | {fmt(c['co2_impact_gt_per_year'])} |")
    else:
        rows1.append(f"| {cid} | {nm} | Community | n/a | — | n/q |")
cand_rows = []
for i in CANDIDATES:
    k = next(k for k in indiv if lever_id(k) == i)
    v = indiv[k]
    cand_rows.append(f"| {i} | {NAME_EN.get(i, human(k))} | Mobility | {'n/c' if v['sec_j'] is None else format(v['sec_j'], '.2f')} | {'?' if v['j'] is None else format(v['j'], '.2f') + (' ⚠' if v['j'] < 0.80 else '')} | n/q |")

t1 = ["**Table 1 (current): Provolution levers: SEC-J and CO₂ impact** *(generated by `_tools/build_manuscript_tables.py` from `canon/data/impact_master.yaml` and `canon/data/co2_master.yaml`; SEC-J per PS-U 2.0 STANDARD; n/c = not calculable; ⚠ = J < 0.80; CO₂ in Gt/year, gross screened potential, overlaps within a domain are already netted in the domain total, so lever values do not add up to it)*",
      "", "| ID | Lever | Domain | SEC-J | J | CO₂ (Gt/year) |", "|----|-------|--------|-------|---|---------------|"] + rows1 + ["", "*Auto-integrate candidates, rated individually, not part of the canonical 61 (SEC-J shown where S, E and C are evidenced):*", "", "| ID | Lever | Domain | SEC-J | J | CO₂ (Gt/year) |", "|----|-------|--------|-------|---|---------------|"] + cand_rows

rows2 = []
tot_n = 0
for L in "ABCDEFGHIJK":
    dkey = next((k for k in co2["domains"] if k.startswith(L + "_")), None)
    if not dkey:
        continue
    dom = co2["domains"][dkey]
    members = [i for i in ids if i[0] == L]
    vals = [v["sec_j"] for k, v in indiv.items() if k.startswith(L) and lever_id(k) not in CANDIDATES]
    if vals and None in vals:
        mean, basis = "n/c", f"{sum(x is not None for x in vals)} of {len(vals)} scored"
    elif vals:
        mean = f"{sum(vals)/len(vals):.2f}"
        basis = f"{len(vals)} scored"
    elif BATCH_KEY.get(L) in batch and batch[BATCH_KEY[L]]["mean_sec_j"] is None:
        mean, basis = "n/c", "S, E or C not evidenced"
    elif BATCH_KEY.get(L) in batch:
        mean = f"{batch[BATCH_KEY[L]]['mean_sec_j']:.2f}"
        basis = "batch"
    else:
        mean, basis = "n/a", ""
    tot_n += len(members)
    rows2.append(f"| {L} {DOM_NAME[L]} | {len(members)} | {mean} ({basis}) | {fmt(dom['total'])}{'' if dom.get('zaehlt_in_summe', True) else ' †'} |")
rows2.append(f"| Community | {len(comm_ids)} | — | {fmt(com['total'])} |")
rows2.append(f"| **Sum (layer 1)** | **{tot_n} + {len(comm_ids)} = {tot_n + len(comm_ids)}** | n/c ({sum(v['sec_j'] is not None for v in indiv.values())} scored) | **{fmt(co2['gesamt']['reduktion_hart'])}** |")
t2 = ["**Table 2 (current): Domain-level summary** *(same sources; SEC-J = mean of the domain, only if S, E and C are evidenced for every lever; CO₂ = domain total from co2_master)*",
      "", "| Domain | n | Mean SEC-J | CO₂ (Gt/year) |", "|--------|---|------------|---------------|"] + rows2

NOTE = ("*Count: 56 levers (domains A–K) + 5 community integrations = 61, as in `canon/STATUS.md` §3. n/q = not CO₂-quantified in `co2_master.yaml` "
        f"(band-4 levers E22, F24, F25, F26 and four of the five community integrations); they carry no CO₂ value and are not part of the −{abs(co2['gesamt']['reduktion_hart']):.2f} Gt/year sum. "
        "Domains A and E to H (†, together −13.2 Gt) act through other levers that are already counted; their values are shown but not summed. "
        "? = CO₂ value not evidenced and not summed (J01, I34, C-2026-008; `canon/decisions/DEC_2026-12-21_co2_posten_vorschlag.md`; B12; `canon/decisions/DEC_2026-12-22_b12_biomasse.md`; B08, B13; `canon/decisions/DEC_2026-12-22_b08_b13_i33.md`). C11 is capped at 80 % of power-sector CO₂ (IEA Electricity 2025; `canon/decisions/DEC_2026-12-21_c11_strom_deckel.md`). D16, D20 and D21 follow Griscom et al. 2017, SI Table S4 (cost-effective, 2030; `canon/decisions/DEC_2026-12-21_entwaldungsstopp_d16.md`, `canon/decisions/DEC_2026-12-21_moorschutz_d21.md`). B14, C15, I33, I39, I40, I41, I42 and I43 follow IPCC AR6 WGIII, Tables 12.3 and 12.4, D14 follows IPCC AR6 WGIII, Chapter 7 (`canon/decisions/DEC_2026-12-26_d14_agroforst.md`); C12, C13 and C14 are 0 because they enable C11 and their effect is counted there (`canon/decisions/DEC_2026-12-26_c12_c14_ermoeglicher.md`); D22 is 0 because its effect is in the methane layer (`canon/decisions/DEC_2026-12-22_belegte_hebel_aufnahme.md`). I41 is net of its overlap with I39 and I33 (`canon/decisions/DEC_2026-12-22_i41_elektroautos.md`), B14 of its overlap with B07 (`canon/decisions/DEC_2026-12-22_b14_industrie_effizienz.md`), I42 and I43 exclude biofuels (`canon/decisions/DEC_2026-12-23_i42_schifffahrt.md`, `canon/decisions/DEC_2026-12-23_i43_luftverkehr.md`). "
        "I35 and I36 are auto-integrate candidates with their own ratings and are not among the 61; their SEC-J is shown where S, E and C are evidenced. Domain totals already net out overlaps; "
        "lever values therefore do not add up to them. n/c = SEC-J not calculable because S, E or C is not evidenced for this lever, "
        "or for at least one lever of the domain; this is not a negative finding "
        "(`canon/decisions/DEC_2026-12-19_E_methode.md`, `canon/decisions/DEC_2026-12-20_s_c_belege_pruefung.md`).*")
block = START + "\n\n" + "\n".join(t1) + "\n\n" + "\n".join(t2) + "\n\n" + NOTE + "\n\n" + END
if "--apply" in sys.argv:
    if START in text:
        text = re.sub(re.escape(START) + r".*?" + re.escape(END), lambda m: block, text, flags=re.S)
    else:
        anchor = "**Table 1: Provolution Applications — SEC Scores and CO₂ Impact**"
        assert text.count(anchor) == 1
        text = text.replace(anchor, block + "\n\n**Table 1a (legacy, Draft v0.1): Provolution Applications — three-axis SEC Scores and CO₂ Impact**")
        a2 = "**Table 2: Domain-Level Summary (legacy snapshot"
        assert text.count(a2) == 1
        text = text.replace(a2, "**Table 2a (legacy, Draft v0.1): Domain-Level Summary (legacy snapshot")
    MS.write_bytes(text.encode("utf-8"))
    print("applied")
else:
    print(block)
