# DEC 2026-12-21: Entwaldungsstopp als neuer Hebel D20, D16 aus Griscom 2017 hergeleitet

**Status:** vorgeschlagen im Pull Request, gilt mit dem Merge · **Datum:** 2026-12-21
**Auftrag:** Yoka, 2026-12-21 (Entscheidungskarte nach der Lückensuche: „Entwaldungsstopp + D16 herleiten“)
**Grundlage:** Lückensuche vom 2026-12-21 (Projektordner `literatur/luecken-hebel/`)
**Betroffen:** `co2_master.yaml` v1.13 · `impact_master.yaml` v2.20 · `overlap_matrix.yaml` v1.3 · `belege.yaml` · Monte-Carlo, Figuren, Tabellen · STATUS · Hebel-Katalog · Band 4 · neu `canon/en/CORRIGENDUM_2026-12-21_DEFORESTATION_D16.md`

## Befund

1. **Kein Hebel deckt Waldschutz ab.** Aufforstung war früher ein eigener Hebel (alte Nummern C09 Aufforstung, C10 Renaturierung, siehe `06_framework_extensions_v1.0_SECJ.md`, E11, E12). Heute steht sie nur als Wort in der Beschreibung von D16. Vermiedene Entwaldung steht nirgends, weder als Hebel noch als Zahl.
2. **D16 hatte keine Herleitung.** −5,0 Gt seit v1.1, dazu „200 Gt kumulativ über 50 Jahre“ ohne Quelle. Band 4 beschreibt D16 als „Regenerative Ag, Aufforstung, Biochar, Wetland-Restoration“.

## Rechnung

Quelle: Griscom et al. 2017 [1], SI Tabelle S4, Spalte „<2°C Mitigation“ (kosteneffizient, < 100 USD/t CO₂e), Bezugsjahr 2030. Alle Zitate stehen in `canon/belege/auszuege/griscom2017_si.txt` und sind gegen das PDF geprüft (SHA-256 852c10f8…).

| Pfad [1] | Maximum (Tg) | 95-%-Spanne (Tg) | kosteneffizient (Tg) | Seite | Kanon |
|---|---:|---|---:|---|---|
| Avoided Forest Conversion | 3.603 | 2.999 – 4.209 | **2.897** (80 %) | S. 23 | **D20 neu: −2,897** |
| Reforestation | 10.124 | 2.727 – 17.867 | 3.037 (30 %) | S. 23 | D16 |
| Biochar | 1.102 | 642 – 1.455 | 331 (30 %) | S. 24 | D16 |
| Peatland Restoration | 815 | 705 – 2.471 | 394 (48 %) | S. 27 | D16 |
| **D16 zusammen** | | | **3.762** | | **D16: −5,0 → −3,762** |

„Wetland-Restoration“ in D16 heißt hier nur Moore. Küsten-Feuchtgebiete stehen schon in K01, K02 und K04 (ebenfalls aus [1]).

## Doppelzählung

- **D20 gegen andere Pfade:** [1] schließt beim Entwaldungsstopp Mangroven, Moore und bewirtschaftete Wälder aus und meldet „no spatial overlap with other pathways“ (SI Tab. S2, S. 12).
- **D20 gegen D17 Hanf (Hanf statt Holz oder Papier):** keine Überschneidung. Weniger Holzeinschlag gehört in [1] zur Waldbewirtschaftung (Natural Forest Management), nicht zum Entwaldungsstopp. Hanfpapier (E11, 12 Mt) ist nicht in der Kanon-Summe, D17 zählt nur die Bindung auf dem Feld.
- **D16 gegen D15:** Der Abzug von 4,0 Gt bleibt. D15 (−4,0, ohne Herleitung) zählt damit weiter nicht zusätzlich; das Netto der Gruppe ist wie bisher der D16-Wert. Inhaltlich überlappt die neue D16 kaum mit D15 (Kohlenstoff im Ackerboden). Ob D15 zusätzlich zählt, entscheidet erst eine eigene Herleitung von D15.
- **Innerhalb [1]:** Wiederbewaldung ist um die Beweidungspfade bereinigt (Tab. S2). Die Summe 11,321 Gt in [1] ist ohne Doppelzählung.

## Folgen

| Wert | vorher | **neu** |
|---|---:|---:|
| D16 | −5,0 (ohne Herleitung) | **−3,762** |
| D20 Entwaldungsstopp | – | **−2,897** |
| Domäne D | −5,17 | **−6,83** |
| CO₂-Potenzial (reduktion_hart) = Gesamtpotenzial | −29,22 | **−30,88** |
| Anteil an 57,7 Gt | 50,6 % | **53,5 %** |
| CO₂ netto B (Monte-Carlo) | −15,6 [−19,9 … −11,7] | **−16,7 [−21,2 … −12,6]** |
| CO₂ netto A / C / S | −11,6 / −22,3 / −2,35 | **−12,5 / −23,6 / −2,92** |
| alle Treibhausgase brutto | −43,07 | **−44,73** |
| alle Treibhausgase netto B | −26,2 [−30,8 … −22,0] | **−27,2 [−32,0 … −22,8]** |
| Hebel im Kanon | 49 | **50** |
| belegte Kanon-Werte (belege.yaml) | 9 | **11** |

Belegt (Primärquelle) sind damit 3,7 (B07) + 0,12 (D17) + 0,95 (K) + 3,762 (D16) + 2,897 (D20) = **11,43 Gt**, rund **37 %** von 30,88 (vorher rund 16 %).

S, E, C, J und SEC-J bleiben unverändert. D20 hat keine SEC-J-Bewertung (nicht bewertet, kein Natur-Tor geprüft).

## Offen

1. **Bezugsjahr:** [1] rechnet für 2030. Der Kanon gilt für 2025 bis 2050. Wiederbewaldung bindet über Jahrzehnte, sättigt aber; Entwaldungsstopp wirkt, solange es Entwaldungsdruck gibt.
2. **Kostenschwelle:** Übernommen ist die kosteneffiziente Spalte (< 100 USD/t). Das Maximum wäre für D20 3,603 und für D16 12,041 Gt.
3. **D15:** eigene Herleitung steht aus (siehe oben).
4. **Fläche:** 50 Mio. ha Hanf (D17) und Wiederbewaldung (D16) können um Land konkurrieren; Hanf auf gerodeten Flächen würde den Entwaldungsstopp unterlaufen. Vorschlag, nicht entschieden: für D17 kein Anbau auf nach 2020 gerodeten Flächen.
5. **Weitere Wald- und Moor-Pfade aus [1]** sind nicht aufgenommen: Moorschutz 0,678, Waldbewirtschaftung 0,882, Plantagen 0,266, Feuer 0,127, Brennholz 0,110, Grünland 0,035 Gt (zusammen 2,098). Entscheidung offen.
6. **Neuere Schätzungen:** Roe et al. 2021 [2] und IPCC AR6 WGIII Kap. 7 [3] (Wälder und andere Ökosysteme 7,3 (3,9–13,1) Gt/Jahr, 2020–2050) als Gegenprobe; Einzelwerte von [2] stehen nur in einer Abbildung.

## Quellen

1. Griscom, B. W. et al. (2017): Natural climate solutions. *PNAS* 114(44), 11645–11650. https://doi.org/10.1073/pnas.1710465114. Gelesen: SI Appendix, Tab. S2 und S4 (PDF von Yoka). Die Berichtigung von 2019 betrifft Abb. S1–S3 und Tab. S3, nicht diese Werte.
2. Roe, S. et al. (2021): Land-based measures to mitigate climate change. *Global Change Biology* 27, 6025–6058. https://doi.org/10.1111/gcb.15873. Gelesen: Volltext (PMC9293189).
3. IPCC (2022): AR6 WGIII, Kap. 7, Executive Summary, S. 7-5.
