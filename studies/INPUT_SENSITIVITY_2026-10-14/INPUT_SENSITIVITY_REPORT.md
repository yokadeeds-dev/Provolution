# Input-Sensitivität pro Hebel (Roadmap Paket 1)

**Stand:** 2026-10-14, Werte neu gerechnet 2026-12-20 (co2_master v1.11, ohne die indirekten Domänen A, E bis H, D17 vorläufig −0,12) · **Charakter:** Studie (reproduzierbar, seed 42) · **Roadmap:** [`canon/decisions/DEC_2026-10-14_roadmap_external_validation.md`](../../canon/decisions/DEC_2026-10-14_roadmap_external_validation.md) Paket 1
**Reproduzierbar:** `python studies/INPUT_SENSITIVITY_2026-10-14/input_sensitivity.py` → `results.txt`, `tornado_co2_ghg.csv`, `variance_levers.csv`, `Figure_Tornado(.png/.svg)`, `Figure_Tornado_EN(.png/.svg)`

> **Note for external readers (EN):** One-at-a-time tornado analysis of all model inputs (32 lever values since 2026-12-23, incl. B15 refrigerant transition with 0.0, I43 efficient aviation, I42 efficient shipping, B14 industrial energy efficiency, C15 building operation, D14 agroforestry, I39 shift to public transport and cycling, I40 truck and bus efficiency, I41 electric cars and D22 dietary shift at 0.0; J01, I34, B12 and C-2026-008 have no evidenced value; the 17 levers of the indirect domains A and E to H are not part of layer 1; 3 overlap amounts, 6 scenario parameters, 3 gas amounts) on the scenario-B net median, using the same Monte-Carlo draws as the headline (seed 42), plus a variance decomposition of layer-1 input uncertainty per lever. All inputs are read from `canon/data/*.yaml`; nothing is hard-coded. Ranges come from the data files or a documented default (±25 %).

> ⚠️ **Neu gerechnet 2026-12-27 mit co2_master v1.30 und impact_master v2.43** (K01 −0,07, K02 −0,05, K04 −0,05, `canon/decisions/DEC_2026-12-27_kueste_verlustraten.md`; davor K01 −0,16 und K02 −0,13, `canon/decisions/DEC_2026-12-27_kuesten_hebel.md`; I33 −0,48 und Moor-Gase, `canon/decisions/DEC_2026-12-27_i33_d21_bereinigung.md`; C12 bis C14 0,0, `canon/decisions/DEC_2026-12-26_c12_c14_ermoeglicher.md`, dadurch wirkt die Spanne von C11 jetzt voll statt nur zu 68 %; D14 Agroforst −0,8, `canon/decisions/DEC_2026-12-26_d14_agroforst.md`; D16 neu aufgeteilt, −2,3, `canon/decisions/DEC_2026-12-23_d16_wald_biokohle.md`; D15 hergeleitet, −0,372, Overlap D15/D16 jetzt 0, `canon/decisions/DEC_2026-12-23_d15_regenerative_landwirtschaft.md`; I43 Effizienter Luftverkehr neu, `canon/decisions/DEC_2026-12-23_i43_luftverkehr.md`; I42 Effiziente Schifffahrt neu, `canon/decisions/DEC_2026-12-23_i42_schifffahrt.md`; B14 Energieeffizienz Industrie neu, `canon/decisions/DEC_2026-12-22_b14_industrie_effizienz.md`; I41 Elektroautos neu, `canon/decisions/DEC_2026-12-22_i41_elektroautos.md`; B08, B13 nicht belegt, I33 −0,6, `canon/decisions/DEC_2026-12-22_b08_b13_i33.md`; F-Gas-Schicht −1,2, `canon/decisions/DEC_2026-12-22_f_gas_schicht.md`; Methan-Schicht −4,28, `canon/decisions/DEC_2026-12-22_methan_schicht.md`; Lachgas-Schicht −0,49, `canon/decisions/DEC_2026-12-22_lachgas_schicht.md`; B12 nicht belegt, `canon/decisions/DEC_2026-12-22_b12_biomasse.md`; davor v1.16: C15, D14, I39, I40 und D22 neu, `canon/decisions/DEC_2026-12-22_belegte_hebel_aufnahme.md`; davor v1.15: D21 Moorschutz und Wiedervernässung neu, D16 −3,368, `canon/decisions/DEC_2026-12-21_moorschutz_d21.md`; davor v1.14 mit C11 Strom-Deckel −15,0 → −11,04, `canon/decisions/DEC_2026-12-21_c11_strom_deckel.md`; davor v1.13 mit D20 Entwaldungsstopp und D16 −3,762; Schicht 2/3 bereinigt, `canon/decisions/DEC_2026-12-21_co2_posten_vorschlag.md`). Maßgeblich sind jetzt `results.txt`, die CSV-Dateien und die Figuren. Basis: CO₂ netto −15,6, alle Treibhausgase netto −20,0 Gt (Szenario B). Seit 2026-12-23 mit belegten Spannen für C11, D16 und B07 (`canon/decisions/DEC_2026-12-23_zweite_quelle_c11_b07_d16.md`). Größte Treiber beim CO₂: Umsetzungsrate (Swing 3,8) > C11 (2,9) > Rebound (2,7) > D16 (2,1) > Material-Engpässe (2,0); D20 Entwaldungsstopp liegt bei 1,1 (seit 2026-12-26 mit belegter Spanne, `canon/decisions/DEC_2026-12-26_d20_zweite_quelle.md`), B07 bei 0,9, I39 hat 0,44, B14 0,30, I42 0,11, I43 0,14, C15 0,32, I33 0,38, I40 und I41 je 0,26, D14 0,44 und D21 0,44 (beide seit 2026-12-26 mit belegter Spanne, D21: `canon/decisions/DEC_2026-12-26_d21_zweite_quelle.md`). Schicht 3 ist null und fällt als Treiber weg; C11 trägt 50 % der Hebel-Unsicherheit, D16 27 %, D20 7 %, B07 6 %. Tabellen und Befunde in §2–4 unten sind der Stand vom 2026-12-20.

![Tornado](Figure_Tornado.png)

## 1. Frage

Welche Eingangswerte treiben die Netto-Ergebnisse (CO₂ netto −15,0 Gt/a; alle Treibhausgase netto −19,4 Gt CO₂eq/a, jeweils Szenario B; vor der Schutz-Korrektur an der Küste: −15,2 / −19,5; vor der Kürzung der Küsten-Hebel: −15,5 / −19,9; vor der Kürzung von I33: −15,6 / −20,0; vor der Neuaufteilung von D16: −16,1 / −20,4; davor ohne D15: −15,8 / −20,2; ohne I43: −15,8 / −20,1; ohne I42: −15,6 / −19,9; ohne B14: −15,0 / −19,3; ohne I41: −14,7 / −19,1; vor B08/B13/I33: −16,1 / −20,5; vor der F-Gas-Korrektur: −20,2; vor der Methan-Korrektur: −22,7; vor der Lachgas-Korrektur: −26,7; mit B12: −17,7 / −28,3; bis 2026-12-22: −16,3 / −26,9; vor D21: −15,9 / −26,4; bis 2026-12-21 vor dem Strom-Deckel: −16,7 / −27,2; bis 2026-12-20: −31,6 / −40,6) am stärksten? Daraus folgt, wo externe Belege (Pakete 2–4) am meisten bewirken.

## 2. Methode

| Baustein | Umsetzung |
|---|---|
| Tornado | Jede Eingangsgröße einzeln auf ihren unteren bzw. oberen Wert, alle anderen auf Basis. Monte-Carlo mit **identischen Zufallsziehungen** wie `monte_carlo.py` (der Basiswert reproduziert die Headline exakt, per `assert` geprüft). Ergebnis: Δ des Medians von Szenario B. |
| Eingangsgrößen | 24 Hebel-Werte (23 Hebel + 1 Community, `co2_master.yaml`; die 17 Hebel der indirekten Domänen A, E bis H zählen seit 2026-12-20 nicht zu Schicht 1) · 3 Overlap-Beträge (`overlap_matrix.yaml`) · 6 Szenario-Parameter (`monte_carlo.py`) · 3 Gasmengen (`impact_master.yaml`, nur all-GHG) |
| Bandbreiten Hebel | „Bandbreite X bis Y“ aus dem YAML-Kommentar, wo vorhanden (5 Hebel: B13, K01–K04). Sonst **Standard ±25 %** = die dokumentierte Gesamtunsicherheit (`co2_master.yaml` → `uncertainty_assessment.propagation`) |
| Hebel in Overlap-Gruppen | wirken anteilig mit dem Faktor Gruppen-Netto / Gruppen-Brutto (Stand 2026-12-20: B 0,46 · C 0,61 · D15/D16 0,56; seit 2026-12-21 D15/D16 3,368/7,368 = 0,46; seit 2026-12-23 D15/D16 1,00, weil D15 zusätzlich zählt). Die Aufteilung auf Paare ist nicht belegt, deshalb proportional (Annahme) |
| Overlap-Beträge | ±25 % (Standard, gleiche Quelle) |
| Szenario-Parameter | unterer Wert = Szenario A, oberer Wert = Szenario C, alles andere wie B |
| Gasmengen | Unsicherheitsband aus `impact_master.yaml` |
| Varianz-Zerlegung | Schicht-1-Eingangsunsicherheit pro Hebel, analytisch (linear, unabhängige Dreiecksverteilungen) |

## 3. Ergebnisse

### 3.1 Tornado: Top 10 (Swing = Abstand Δ oben ↔ Δ unten, Gt/a)

| Rang | Eingang | Art | CO₂ netto | alle THG netto |
|---:|---|---|---:|---:|
| 1 | Schicht 3 Folgewirkungen | Szenario | **7,4** | 7,4 |
| 2 | Umsetzungsrate (70 % ↔ 85 %) | Szenario | **7,1** | **8,9** |
| 3 | **Overlap Domäne B** (17,0 ± 25 %) | Daten | **5,4** | 5,4 |
| 4 | Rebound-Rate (20 % ↔ 8 %) | Szenario | **4,2** | 4,2 |
| 5 | B07 Kreislaufwirtschaft | Hebel | 3,3 | 3,3 |
| 6 | Schicht 2 Kaskaden | Szenario | 3,1 | 3,1 |
| 7 | C11 Erneuerbare | Hebel | 2,9 | 2,9 |
| 8 | Overlap Domäne C (7,8 ± 25 %) | Daten | 2,5 | 2,5 |
| 9 | Material-Engpässe | Szenario | 2,0 | 2,0 |
| 10 | Klima-Verschlechterung | Szenario | 1,5 | 1,5 |
| | CH₄-Menge / N₂O-Menge | Gas | – | 2,8 / 2,3 |

Vollständige Tabelle: `tornado_co2_ghg.csv` (36 Eingänge).

### 3.2 Varianz-Zerlegung der Hebel-Eingangswerte (Schicht 1)

| Hebel | Anteil |
|---|---:|
| B07 Kreislaufwirtschaft | 47,0 % |
| C11 Erneuerbare | 35,8 % |
| J01 Kreislauf-Gebäude | 3,8 % |
| C-2026-008 Präzisionsfermentation | 3,8 % |
| D16 CO₂-Senken Boden | 3,3 % |
| D15 Regenerative Landwirtschaft | 2,1 % |
| **Top 3 zusammen** | **86,6 %** |

## 4. Befunde

1. **Annahmen über die Umsetzung schlagen jeden Datenwert.** Umsetzungsrate und Folgewirkungen (Schicht 3) bewegen das Ergebnis um 7–9 Gt, der Rebound um rund 4 Gt. Sie sind Szenario-Annahmen und keine Messwerte. Damit ist die größte Unsicherheit eine Frage der Umsetzung, nicht der Hebel-Physik.
2. **Der größte einzelne Daten-Eingang ist ein Overlap, kein Hebel.** Die Doppelzählungs-Bereinigung in Domäne B (17,0 Gt) bewegt das Ergebnis stärker (5,4) als jeder Hebel. Für sie gibt es keine belegten Paar-Koeffizienten (`not_sourced`).
3. **Zwei Hebel tragen vier Fünftel der Hebel-Unsicherheit:** B07 Kreislaufwirtschaft und C11 Erneuerbare (zusammen 83 %).
4. **Schicht 3 (Folgewirkungen) ist beim CO₂ der stärkste Treiber** (über alle Treibhausgase der zweitstärkste), gleichzeitig aber der am wenigsten belegte Teil (Bilanz-Studie §4.6, ±30 %).
5. **Die pauschale Schicht-1-Unsicherheit in `monte_carlo.py` (±10 %) ist eher vorsichtig.** Unabhängig kombinierte Hebel-Bandbreiten ergeben nur σ ≈ 3,9 %. Sind die Fehler der Hebel korreliert (gemeinsame Annahmen), liegt die echte Streuung dazwischen. Die ±10 % bleiben deshalb als konservative Wahl.

## 5. Folgen für die Roadmap

| Paket | Fokus nach diesem Befund |
|---|---|
| 2 Unabhängiger SEC-J-Test | unverändert (betrifft die Bewertung, nicht die Mengen) |
| 3 Rückkopplungen zwischen Domänen | **Schicht 3** und der **Overlap B** zuerst: beide groß und schwach belegt |
| 4 Pilotdaten | **Umsetzungsraten** messen (größter Treiber) und gezielt **B07** und **C11** belegen |

## 6. Grenzen

- Tornado = eine Größe nach der anderen, Wechselwirkungen werden nicht erfasst. Weil das Modell linear-additiv ist, ist der Fehler klein; Umsetzungsrate × Rebound wirken aber multiplikativ.
- Für 19 von 24 Hebeln gilt die Standard-Bandbreite ±25 %. Die Rangfolge hängt deshalb vor allem von der Größe des Hebels ab. Belegte Bandbreiten pro Hebel würden sie schärfen.
- Die anteilige Overlap-Aufteilung ist eine Annahme (Paar-Koeffizienten `not_sourced`).
