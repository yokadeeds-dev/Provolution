# DEC 2026-12-12: Globale Emissions-Baseline (55 Gt) — ENTWURF, nicht entschieden

**Status:** ENTSCHIEDEN 2026-12-12: **Option A** (Yoka: „A“). Umsetzung im selben Tag, siehe Abschnitt „Umsetzung“. Die Außenwirkung (Headline „über 100 % der globalen Emissionen“) ändert sich damit: Schicht 1 = 98,9 %, Gesamtpotenzial = 148 %.

## Frage

Alle Anteilswerte im Kanon beziehen sich auf eine Baseline von **55,0 Gt CO₂eq/a** (`canon/data/co2_master.yaml` `global_emissions_baseline`, Kommentar „2023“; `monte_carlo.py`, `ghg_monte_carlo.py` und die Abbildungsskripte tragen 55.0 fest ein). Eine Quelle ist im YAML nicht genannt. Das Manuskript zitiert [1] (IPCC AR6 WGIII). Ist 55 Gt noch die richtige Bezugsgröße?

## Befund (2026-12-12)

| Quelle | Wert | Jahr | Anmerkung |
|---|---|---|---|
| Kanon (co2_master.yaml) | 55,0 Gt CO₂eq/a | „2023“ | keine Quellenangabe im YAML |
| UNEP Emissions Gap Report 2025 (Pressemitteilung 2025-11-04) | 57,7 Gt CO₂eq/a | 2024 | +2,3 % gegenüber dem Vorjahr; geprüft gegen die UNEP-Seite |
| IPCC AR6 WGIII SPM | 59 ± 6,6 Gt CO₂eq/a | 2019 | laut Suchtreffern; SPM-Kopien als Vorabfassung markiert, Endtext vor Zitat prüfen |

55 Gt ist also **kein IPCC-Wert** und liegt unter dem jüngsten UNEP-Wert. Das Manuskript schreibt „As of 2025 … approximately 55 Gt/year [1]“. Das deckt [1] nicht.

## Auswirkung je Baseline (alle anderen Zahlen unverändert)

| Größe | 55 Gt (heute) | 57,7 Gt (UNEP 2024) | 59 Gt (IPCC 2019) |
|---|---:|---:|---:|
| Brutto-Potenzial Schicht 1 (−57,05) | 103,7 % | **98,9 %** | 96,7 % |
| Gesamtpotenzial (−85,55) | 155,5 % | 148,3 % | 145,0 % |
| CO₂ netto Szenario B (−42,2) | 76,7 % | 73,1 % | 71,5 % |
| CO₂ netto Stresstest (−14,3) | 26,0 % | 24,8 % | 24,2 % |
| all-GHG netto (−51,2) | 93,1 % | 88,7 % | 86,8 % |
| all-GHG brutto (−68,90) | 125,3 % | 119,4 % | 116,8 % |

**Folge für die Aussage:** Bei 57,7 Gt fällt das Brutto-Potenzial unter 100 %. Die Aussage „übersteigt die globalen Emissionen, netto-negativ möglich“ trägt dann für Schicht 1 nicht mehr, nur noch für das Gesamtpotenzial (−85,55) und all-GHG brutto. Das ist eine inhaltliche Änderung der Headline, keine Rundung.

Hinweis: Schicht 1 ist CO₂-basiert, die Baseline ist all-GHG (CO₂eq). Der Vergleich mischt Metriken (STATUS §2 weist das bei all-GHG netto bereits aus).

## Optionen

| | Option | Wirkung | Aufwand |
|---|---|---|---|
| **A (Empfehlung)** | Baseline auf **57,7 Gt (2024, UNEP EGR 2025)** setzen, mit Quelle und Jahr im YAML (`global_emissions_baseline`, `_quelle`, `_jahr`) | Aktuell und belegt. Headline wird „≈ 99 % der globalen Emissionen“. | Mittel: co2_master, impact_master, STATUS, Monte-Carlo-/Abbildungsskripte (lesen die Konstante künftig live aus dem YAML), Texte, Konsistenz-Audit-Check für Quelle + Wert |
| B | 55 Gt beibehalten, aber **ausdrücklich als Konvention benennen** (gerundet, Jahr 2023, Quelle ergänzen) | Keine Zahl ändert sich. Reviewer-Angriffsfläche bleibt: Basiswert liegt unter dem Stand 2024. | Gering |
| C | 59 Gt (IPCC AR6, 2019) | Gut zitierbar, aber veraltet und konservativer als nötig | Mittel |

## Empfehlung

**A.** Gründe: (1) belegbar mit einer Primärquelle, (2) aktuell, (3) mit der geplanten Quellenpflicht im YAML sofort prüfbar, (4) der Wegfall von „>100 %“ ist ehrlicher als eine Baseline, die niemand zuordnen kann. Die Anpassung der Texte (README, STATUS, Manuskript) folgt nach der Entscheidung in einem eigenen PR.

## Betroffene Stellen bei A (Auswahl)

`canon/data/co2_master.yaml` (Zeilen 126, 132, 282), `canon/data/impact_master.yaml` (Anteilswerte), `canon/STATUS.md` §2, `studies/CO2_BILANZ_2026-05-28/*.py`, `canon/en/00_Executive_Summary_EN.md`, `canon/LIMITATIONS.md`, `manuscript/MANUSCRIPT_CONSOLIDATED_v0.2.md` (Abstract, §1.1, §5.1, Conclusion), `README.md`. Eingefrorene Dokumente (v0.1, BLIND, Cover Letter, Corrigenda) bleiben unverändert.

## Entscheidung

**A** (Yoka, 2026-12-12): Baseline **57,7 Gt CO₂eq/a (2024, UNEP EGR 2025)** mit Quelle, Jahr und URL in `co2_master.yaml` (`validation.global_emissions_baseline*`).

## Umsetzung (2026-12-12)

- `co2_master.yaml`: Baseline 57,7, Jahr, Quelle, URL; `anteil_global_emissions` 0,989; `impact_master.yaml` gleich.
- `studies/CO2_BILANZ_2026-05-28/`: `monte_carlo.py` liest die Baseline live aus der YAML; `ghg_monte_carlo.py` und die drei Figurenskripte übernehmen sie von dort. Skripte, Ergebnisse und Figuren neu erzeugt. Medianwerte unverändert (−42,2 / −14,3 / −51,2), nur die Prozentspalten ändern sich (Szenario B 73,1 %, all-GHG netto B 88,8 %).
- `_tools/spec_consistency_audit.py`: neuer Check, dass Jahr, Quelle und URL der Baseline im YAML stehen.
- Texte: `canon/STATUS.md`, `canon/LIMITATIONS.md` Nr. 2, Band 4 DE (3 Stellen), Executive Summary EN, Figurenlegenden DE/EN, `manuscript/MANUSCRIPT_CONSOLIDATED_v0.2.md`.
- Unverändert (eingefroren oder datiert): Manuskript v0.1, BLIND, Cover Letter, Corrigenda, ältere DEC-Dateien, `CO2_BILANZ_KOMPLETT.md` (Stand 2026-05-28, Hinweis ergänzt).
