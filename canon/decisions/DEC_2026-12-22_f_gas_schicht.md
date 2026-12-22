# DEC 2026-12-22: F-Gas-Schicht belegt und auf −1,2 Gt angehoben

**Status:** vorgeschlagen im Pull Request, gilt mit dem Merge nach Entscheidung von Yoka · **Datum:** 2026-12-22
**Auftrag:** Yoka, 2026-12-22 (F-Gas-Werte prüfen)
**Grundlage:** `studies/F_GASE_2026-12-22/PRUEFUNG_F_GASE_2026-12-22.md`
**Betroffen:** impact_master v2.29 · overlap_matrix · STATUS · LIMITATIONS #16 · Manuskript v0.2 · Bilanz-Studien

## Entscheidung

- **F-Gase gesamt: −0,7 [−1,0; −0,5] → −1,2 [−1,5; −0,7] Gt CO₂eq** (IPCC AR6 WGIII Tab. 12.4, 2030, unter 100 USD/t).
- **Umfang:** alle F-Gase, vor allem Kältemittel in Kühlung und Klimaanlagen. Keine Aufteilung nach Quellen, weil der IPCC nur die Summe nennt. In `impact_master.yaml` steht der Betrag bei Domäne B, Domäne C ist 0.

## Begründung

Die alten Werte hatten keine Quelle. Der SF₆-Teil (−0,3) lag über allen SF₆-Emissionen (0,21 Gt, 2018, [Simmonds et al. 2020](https://doi.org/10.5194/acp-20-7271-2020)).

## Folgen

| Größe | vorher | jetzt |
|---|---:|---:|
| alle Treibhausgase, brutto | −35,51 | **−36,01** |
| alle Treibhausgase netto, Szenario B | −20,2 [−24,7; −16,2] | **−20,5 [−25,0; −16,4]** |
| Szenario A / C / S | −15,8 / −27,5 / −5,3 | **−16,1 / −27,9 / −5,5** |

## Unverändert

Alle CO₂-Werte, SEC-J, Methan und Lachgas. **Offen:** Ein Teil der Einsparung ist durch das Kigali-Abkommen schon vereinbart; ein eigener Hebel für Kältemittel fehlt.
