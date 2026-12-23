# DEC 2026-12-23: D15 Regenerative Landwirtschaft hergeleitet (−4,0 → −0,372 Gt, zählt jetzt zusätzlich)

**Status:** gilt mit dem Merge; gemergt nach Empfehlung der Session gemäß Yokas Merge-Regel vom 2026-12-21, ohne eigene Einzelentscheidung von Yoka · **Datum:** 2026-12-23
**Auftrag:** Yoka, 2026-12-23 (D15 prüfen)
**Grundlage:** `studies/REGENERATIVE_LANDWIRTSCHAFT_2026-12-23/PRUEFUNG_REGENERATIVE_LANDWIRTSCHAFT_2026-12-23.md`
**Betroffen:** co2_master v1.23 · impact_master v2.35 · overlap_matrix v1.6 · belege (D15 neu belegt) · zu_pruefen v0.7 · STATUS · LIMITATIONS #2, #16 · Hebel-Katalog v1.34 · Band 4 (DE, EN) · Manuskript v0.2 · Bilanz-Studien

## Entscheidung

1. **D15: −0,372 Gt** (Bandbreite −0,04 bis −0,46) statt −4,0 ohne Herleitung. Gezählt werden nur **Zwischenfrüchte** auf Acker: Griscom et al. 2017, SI Tab. S4, S. 24, „Conservation Agriculture“, < 100 USD/t, 2030 (90 % von 413 Tg).
2. **D15 zählt jetzt zusätzlich zu D16.** Bisher wurden die −4,0 voll mit D16 verrechnet. D16 enthält seit 2026-12-21 nur Wiederbewaldung (andere Fläche) und Biokohle (laut Griscom SI Tab. S2 additiv). Der Overlap sinkt von 4,0 auf 0.
3. **Kein Wert für pfluglosen Anbau.** Griscom lässt ihn aus, weil der Gewinn in tieferen Schichten verschwindet und Lachgas zunehmen kann (SI S. 66-67).
4. **Neu auf „zu prüfen“, zählt in keiner Summe:** weiterer Bodenaufbau auf Acker und Weide, 0 bis −1,43 Gt.

## Folgen

| Größe | vorher | jetzt |
|---|---:|---:|
| Hebel | 60 | 60 |
| Domäne D | −7,95 | **−8,32** |
| reduktion_hart | −29,55 (51,2 %) | **−29,92 (51,9 %)** |
| CO₂ netto, Szenario B | −15,83 [−20,2; −11,9] | **−16,07 [−20,4; −12,1]** |
| CO₂ netto, Stresstest S | −2,46 | **−2,59** |
| alle Treibhausgase, brutto | −35,52 | **−35,89** |
| alle Treibhausgase netto, Szenario B | −20,2 [−24,6; −16,2] | **−20,4 [−24,9; −16,4]** |
| Prognosezeile „zu prüfen“ | −0,7 bis −4,3 | **−0,7 bis −5,8** |

## Offen

Der Wert je Hektar ist umstritten (Chaplot & Smith 2023 gegen Poeplau et al. 2024). Lachgas aus Zwischenfrüchten ist nicht abgezogen. Bindung im Boden ist umkehrbar und endet mit der Sättigung. S, E und C von D15 bleiben unbelegt.
