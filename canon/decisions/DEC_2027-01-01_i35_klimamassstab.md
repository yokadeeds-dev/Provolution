# DEC 2027-01-01: I35 Tempo-Assistent, S am Klimaziel gemessen

**Status:** entschieden von Yoka (Auswahl „Am Klimaziel, S = 0,25“) · **Datum:** 2027-01-01
**Grundlage:** `studies/PAPER_A_QUELLEN_2027-01-01/REPORT.md` · ersetzt den S-Wert von I35 aus `DEC_2026-12-20_s_c_belege_pruefung.md`

## Entscheidung

S von I35 sinkt von 0,50 auf **0,25**. Maßstab ist das Klimaziel wie bei den anderen Hebeln, nicht die Zahl der Unfälle.

## Beleg

- Carsten & Tate 2005 (10.1016/j.aap.2004.02.007): Kraftstoff −8 % innerorts, −3 % Landstraße, −1 % Autobahn (Modell, alle Fahrzeuge mit festem ISA).
- Nötig für 2 °C: 35 % weniger Emissionen bis 2035 gegenüber 2019 (UNEP Emissions Gap Report 2025, Kernaussagen). Verhältnis höchstens 0,23, nächste Stufe 0,25.

## Vorbehalt

0,25 ist eine **Obergrenze**. Im britischen Feldversuch (Carsten, Vortragsfolien) lag CO₂ zwischen −5,8 und +2,8 %, je nach Tempolimit und Rechenweg. `zu_pruefen.yaml` führt das Vorzeichen als unsicher. Nach dieser Lesart wäre auch 0 vertretbar. Der Wert behält deshalb in Paper A die Kennzeichnung †.

## Folgen

| Größe | vorher | jetzt |
|---|---:|---:|
| S von I35 | 0,50 | **0,25** |
| SEC-J von I35 | ? | ? (E und C fehlen) |
| Median der Änderung, S / alle 33 Werte | −0,63 / −0,40 | −0,65 / −0,42 |
| CO₂-Summen, J, C11 (0,64) | unverändert | unverändert |

Der große Nutzen für die Verkehrssicherheit bleibt unbestritten und steht weiter im J-Wert (0,75).
