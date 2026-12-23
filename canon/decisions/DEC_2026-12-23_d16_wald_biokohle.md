# DEC 2026-12-23: D16 Wald und Biokohle neu aufgeteilt (−3,368 → −2,3 Gt)

**Status:** gilt mit dem Merge; gemergt nach Empfehlung der Session gemäß Yokas Merge-Regel vom 2026-12-21, ohne eigene Einzelentscheidung von Yoka · **Datum:** 2026-12-23
**Auftrag:** Yoka, 2026-12-23 (Wald und Biokohle neu aufteilen)
**Grundlage:** `studies/WALD_BIOKOHLE_2026-12-23/PRUEFUNG_WALD_BIOKOHLE_2026-12-23.md`
**Betroffen:** co2_master v1.25 · impact_master v2.37 · overlap_matrix v1.7 · belege · STATUS · LIMITATIONS #2, #16 · Hebel-Katalog v1.36 · Band 4 (DE, EN) · Manuskript v0.2 · Bilanz-Studien

## Entscheidung

1. **Wald: 1,2 statt 3,037 Gt.** Roe et al. 2021 rechnen mit Kostenkurven je Land. Griscom et al. 2017 setzen pauschal 30 % eines biophysikalischen Maximums an.
2. **Biokohle: 1,1 statt 0,331 Gt.** Mittlerer Wert des IPCC (Spanne 0,3 bis 1,8). Roe nennt 1,8, also genau die Obergrenze des IPCC; gezählt wird die Mitte.
3. **Bandbreite −1,5 bis −4,84:** unten Wald 1,2 + Biokohle 0,3, oben Wald 3,037 (Griscom) + Biokohle 1,8. Eigene Setzung.
4. **Overlap bleibt 0.** Agrarhebel mit Biokohle zusammen 2,031 Gt, unter dem Deckel von 4,1 Gt (IPCC AR6 SPM C.9.1).

## Folgen

| Größe | vorher | jetzt |
|---|---:|---:|
| Hebel | 61 | 61 |
| Domäne D | −8,32 | **−7,25** |
| reduktion_hart | −29,92 (51,9 %) | **−28,85 (50,0 %)** |
| CO₂ netto, Szenario B | −16,07 [−20,4; −12,1] | **−15,39 [−19,6; −11,6]** |
| CO₂ netto, Stresstest S | −2,59 | **−2,22** |
| alle Treibhausgase, brutto | −35,89 | **−34,82** |
| alle Treibhausgase netto, Szenario B | −20,4 [−24,9; −16,4] | **−19,7 [−24,1; −15,8]** |

## Offen

Der IPCC-Wert für Biokohle ist über eine Zweitquelle gelesen, der Waldwert über Vortragsfolien der Erstautorin von Roe et al. 2021. Beide Wortlaute sind am Original zu bestätigen. Erntereste reichen nur einmal: für Biokohle, Bodenaufbau oder Brennstoff.
