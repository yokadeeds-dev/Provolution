# Carbon-Flow-Sankey — gescreentes Potenzial → realistischer Netto-Wert

**Stand:** 2026-05-30 · **Charakter:** Reviewer-Supplement (Hälfte 2 von Punkt 4) · **Companion zu:** [`canon/STATUS.md`](../../canon/STATUS.md) §2, [`canon/LIMITATIONS.md`](../../canon/LIMITATIONS.md) #2/#16

Visualisiert für Reviewer-Q4 (Double-Counting / „Überclaiming?“), dass die Headline-Potenziale **gescreente Ceilings, keine Prognosen** sind — und wo die Reduktion zwischen Brutto-Potenzial und realistischem Netto-Median liegt.

![Carbon-Flow-Sankey](carbon_flow_sankey.png)

## Was die Figur zeigt

- **Brutto-Gesamt −32,54 Gt** = **Hard-CO₂ −32,54** (Schicht 1, direkt). Die frühere „weiche Vermeidung“ (−28,5) ist seit 2026-12-21 gestrichen, weil sie ohne Herleitung stand (`canon/decisions/DEC_2026-12-21_co2_posten_vorschlag.md`).
- **Hard-CO₂ −32,54** spaltet in den **realistischen Netto-Median −17,7** (Monte-Carlo Szen. B) + **Umsetzungs-/Unsicherheits-Abschlag −14,8**.
- **Nicht enthalten:** die indirekten Domänen A, E bis H (−13,2 Gt). Sie wirken über andere, schon gezählte Hebel (seit 2026-12-20).
- **Annotation:** 50 %-Umsetzungs-Stresstest (Szen. S) → Netto **−3,5**; Overlap-Beispiel **Gruppe B (B07, B09, B10) brutto −6,2 → −3,7** (Doppelzählung bereits in den Domain-Totalen entfernt).

**Kernbotschaft:** Die −32,54 sind eine Potenzial-Obergrenze unter Annahmen; der **kommunizierbare realistische Wert ist der Monte-Carlo-Median −17,7 Gt** (bzw. −3,5 im Stresstest). Overlaps sind bereits bereinigt — kein Double-Counting auf Domain-Ebene.

## Reproduktion

```
python studies/CARBON_FLOW_2026-05-30/build_carbon_flow_sankey.py
```

Brutto-Werte (−32,54; weiche Vermeidung 0) werden **live aus `canon/data/co2_master.yaml`** gelesen; die Monte-Carlo-Netto-Werte (−17,7 / −3,5) stammen seit 2026-10-14 live aus `percentiles.csv` (vorher dokumentierte Konstante aus der Bilanz-Studie (`studies/CO2_BILANZ_2026-05-28/`, `monte_carlo.py`)). Output: `carbon_flow_sankey.png` + `.svg`.

## Grenzen

- Aggregat-Darstellung (Domain-/Schicht-Ebene), nicht hebel-granular.
- Die **Inter-Domain-Rückkopplung** (dekarbonisiert C den Strom → ändert sich die B-Materialvorkette?) ist **nicht** modelliert (offener Punkt, LIMITATIONS #16).
- Monte-Carlo-Werte als Konstante eingebettet (Quelle zitiert); bei Re-Run der Bilanz aktualisieren.

---

*Companion: [`canon/STATUS.md`](../../canon/STATUS.md) · [`studies/CONSISTENCY_MATRIX_2026-05-30/`](../CONSISTENCY_MATRIX_2026-05-30/CONSISTENCY_MATRIX_REPORT.md) (Hälfte 1 von Punkt 4) · [`studies/CO2_BILANZ_2026-05-28/`](../CO2_BILANZ_2026-05-28/CO2_BILANZ_KOMPLETT.md).*
