# DEC 2026-12-22: Neuer Hebel B14 Energieeffizienz Industrie (−0,94 Gt)

**Status:** vorgeschlagen im Pull Request, gilt mit dem Merge nach Entscheidung von Yoka · **Datum:** 2026-12-22
**Auftrag:** Yoka, 2026-12-22 (Energieeffizienz der Industrie prüfen)
**Grundlage:** `studies/INDUSTRIE_EFFIZIENZ_2026-12-22/PRUEFUNG_INDUSTRIE_EFFIZIENZ_2026-12-22.md`
**Betroffen:** co2_master v1.20 · impact_master v2.32 · overlap_matrix · belege (neue Quelle `unepccc2024_industrie`) · STATUS · LIMITATIONS #2, #16 · Hebel-Katalog v1.31 · Band 4 · Manuskript v0.2 · Bilanz-Studien

## Entscheidung

1. **B14 Energieeffizienz Industrie: −0,94 Gt** (Bandbreite −0,70 bis −1,17), Status `yaml-only`, SEC-J nicht bewertet. Umfang: sparsamere Nutzung von Brennstoffen, kein Strom.
2. **Quelle:** IPCC AR6 WGIII Tab. 12.3, 1,14 Gt CO₂eq, 2030, ±25 %, unter 20 USD/t. Gegenprobe UNEP-CCC 2024: 1,0 Gt.
3. **Überschneidung mit B07:** 1,14 × (14,2 − 3,7) / (14,2 − 0,93 − 0,48) = 0,94. Der IPCC hat 1,41 Gt Materialeinsparung schon berücksichtigt, B07 zählt 3,7 Gt. Die Formel ist eine Setzung von Provolution.
4. **B11** bleibt additiv: Der IPCC bereinigt die Industrie-Optionen untereinander. Derselbe Abzug ergäbe dort 1,91 Gt, der Kanon-Wert 1,8 liegt darunter.
5. **C-2026-007** (Energie-Effizienz als Querschnittsprinzip) bleibt bei 0,0.

## Folgen

| Größe | vorher | jetzt |
|---|---:|---:|
| Hebel | 57 | **58** |
| Domäne B | −5,5 | **−6,44** |
| reduktion_hart | −28,24 (48,9 %) | **−29,18 (50,6 %)** |
| CO₂ netto, Szenario B | −15,0 [−19,1; −11,2] | **−15,6 [−19,9; −11,7]** |
| CO₂ netto, Stresstest S | −2,00 | **−2,33** |
| alle Treibhausgase, brutto | −34,21 | **−35,15** |
| alle Treibhausgase netto, Szenario B | −19,3 [−23,6; −15,5] | **−19,9 [−24,3; −16,0]** |

## Offen

Rebound: Bei Effizienz kann er größer sein als die pauschalen 15 % in Szenario B. Der Abzug mischt 2030 und 2050. SEC-J und Natur-Tor fehlen.
