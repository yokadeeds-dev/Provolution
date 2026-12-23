# DEC 2026-12-21: C11 Erneuerbare auf den Stromsektor gedeckelt

**Status:** vorgeschlagen im Pull Request, gilt mit dem Merge · **Datum:** 2026-12-21
**Auftrag:** Yoka, 2026-12-21 (Entscheidungskarte nach dem Literaturabgleich: „A: Streng (Summe −27,0 Gt)“)
**Grundlage:** Belegprüfung Stufe 1, Runde 3 (größte summenwirksame Werte ohne Herleitung: C11, D16, D15)
**Betroffen:** `co2_master.yaml` v1.14 · `impact_master.yaml` v2.22 · `overlap_matrix.yaml` (Gruppe C) · `belege.yaml` · `_tools/check_belege.py` · Monte-Carlo, Figuren, Tabellen · STATUS · Hebel-Katalog · Band 4 · neu `canon/en/CORRIGENDUM_2026-12-21_POWER_CAP_C11.md`

## Befund

1. **C11 lag über dem ganzen Stromsektor.** C11 stand seit Januar 2026 ohne Herleitung bei −15,0 Gt. Die gesamte Stromerzeugung stieß 2024 rund 13,8 Gt CO₂ aus [1]. Band 4 beschreibt C11 als „Erneuerbare 20%→80%“.
2. **D15 und D16 zusammen über der IPCC-Obergrenze.** IPCC AR6 [2] nennt für die ganze Landwirtschaft 1,8–4,1 Gt CO₂e/Jahr.

## Entscheidung (Option A) und Umsetzung

| Teil | Karte | Umsetzung |
|---|---|---|
| C11 | 80 % × 13,8 Gt | **C11 −15,0 → −11,04**; Domäne C (Absorber C11) −12,3 → −11,04; Overlap C 7,8 → 5,1 |
| D15 + D16 | höchstens 4,1 Gt | **keine Änderung nötig.** Seit v1.13 (PR 97, nach dem Abgleich gemergt) zählt die Gruppe D15/D16 netto 3,762 Gt (D16 aus Griscom 2017). Das liegt schon unter 4,1. D15 bleibt unbelegt und zählt nicht zusätzlich. |

Die Karte nannte −27,0 Gt als neue Summe. Sie ging von −29,22 aus. Mit dem inzwischen gemergten D20 Entwaldungsstopp (−2,897) ergibt sich **−30,88 + 1,26 = −29,62 Gt** (51,3 % von 57,7 Gt).

## Folgen

| Größe | vorher | jetzt |
|---|---:|---:|
| Schicht 1 (reduktion_hart) | −30,88 (53,5 %) | **−29,62 (51,3 %)** |
| CO₂ netto, Szenario B | −16,7 [−21,2; −12,6] | **−15,9 [−20,2; −11,9]** |
| CO₂ netto, Stresstest S | −2,92 [−5,9; −0,3] | **−2,49 [−5,3; +0,1]** |
| alle THG brutto | −44,73 | **−43,47** |
| alle THG netto, Szenario B | −27,2 [−32,0; −22,8] | **−26,4 [−31,1; −22,2]** |

Neu: Die obere Grenze des 90-%-Intervalls im Stresstest liegt knapp über null.

## Härtung im Code

- Neue Bedeutung `minderungsanteil` in `check_belege.py`: wegfallender Anteil eines Bestands, in %, höchstens 100, nur zusammen mit einem `bestand`. Ein `anteil` (Anteil an etwas) trägt weiter nie einen Kanon-Wert.
- Zahlen mit Leerzeichen als Tausendertrenner („13 800“) werden erkannt.
- Fehlfälle 11 (Minderungsanteil ohne Bestand) und 12 (über 100 %) laufen im Selbsttest mit.
- Die Summe in der Fußnote der Manuskript-Tabellen kommt jetzt aus der YAML (`build_manuscript_tables.py`), nicht mehr von Hand.

## Offen

1. **80 % ist eine Vereinfachung.** Band 4 meint den Ziel-Anteil der Erneuerbaren. Geht der fossile Anteil von 80 auf 20 % zurück, fallen physikalisch rund 75 % des heutigen Strom-CO₂ weg, also etwa −10,35 Gt. Nachfragewachstum (E-Mobilität, Wärmepumpen) ist nicht berücksichtigt. **Geklärt 2026-12-23:** Der Startwert 80 % fossil war falsch, −11,04 bleibt (`DEC_2026-12-23_c11_herleitung.md`).
2. **Wortlaut der Quellen:** IEA [1] und IPCC [2] sind über einen Web-Abruf gelesen, nicht aus dem PDF. Der Auszug `canon/belege/auszuege/iea2025_electricity.txt` ist deshalb als „PDF-Abgleich fehlt“ markiert.
3. **C12–C14** (Speicher, Smart Grid, dezentral) bleiben ohne Herleitung; sie zählen über den Overlap nicht zusätzlich.

## Quellen

1. IEA (2025): *Electricity 2025. Analysis and forecast to 2027*, Kapitel Emissions. https://www.iea.org/reports/electricity-2025/emissions („At about 13 800 million tonnes of CO2 in 2024, emissions from electricity generation remain the highest of any sector.“)
2. IPCC (2022): AR6 WGIII, Summary for Policymakers, C.9.1. https://www.ipcc.ch/report/ar6/wg3/chapter/summary-for-policymakers/
3. IPCC (2022): AR6 WGIII, Kap. 12, Supplementary Material, S. 12SM-3 (Solar 2–7, Wind 2,1–5,6 Gt CO₂ im Jahr 2030; Gegenprobe).
