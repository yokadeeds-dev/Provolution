# DEC 2026-12-26: D14 Agroforst angehoben (−0,439 → −0,8 Gt)

**Status:** gilt mit dem Merge; gemergt nach Empfehlung der Session gemäß Yokas Merge-Regel vom 2026-12-21, ohne eigene Einzelentscheidung von Yoka · **Datum:** 2026-12-26
**Auftrag:** Yoka, 2026-12-26 (Agroforst prüfen)
**Grundlage:** `studies/AGROFORST_2026-12-26/PRUEFUNG_AGROFORST_2026-12-26.md`
**Betroffen:** co2_master v1.26 · impact_master v2.38 · overlap_matrix v1.8 · belege · STATUS · LIMITATIONS #2, #16 · Hebel-Katalog v1.37 · Band 4 (DE, EN) · Manuskript v0.2 · Bilanz-Studien

## Entscheidung

1. **0,8 statt 0,439 Gt.** Mittlerer Wert des IPCC (AR6 WGIII, Kap. 7, Spanne 0,4 bis 1,1), unter 100 USD je Tonne, Mittel 2020 bis 2050.
2. **Umfang erweitert:** Acker und Weide. Der alte Wert (Griscom et al. 2017) galt nur für Äcker.
3. **Nicht 1,1 (Roe et al. 2021):** Das ist die Obergrenze des IPCC und beruht auf pauschal 10 % Umsetzung, nicht auf einer Kostenrechnung.
4. **Bandbreite −0,4 bis −1,1** nach IPCC.
5. **Overlap bleibt 0.** Agrarhebel mit Biokohle zusammen 2,392 Gt, unter dem Deckel von 4,1 Gt (IPCC AR6 SPM C.9.1).

## Folgen

| Größe | vorher | jetzt |
|---|---:|---:|
| Hebel | 61 | 61 |
| Domäne D | −7,25 | **−7,61** |
| reduktion_hart | −28,85 (50,0 %) | **−29,21 (50,6 %)** |
| CO₂ netto, Szenario B | −15,39 [−19,6; −11,6] | **−15,61 [−19,9; −11,7]** |
| CO₂ netto, Stresstest S | −2,22 | **−2,34** |
| alle Treibhausgase, brutto | −34,82 | **−35,18** |
| alle Treibhausgase netto, Szenario B | −19,7 [−24,1; −15,8] | **−20,0 [−24,4; −16,0]** |

## Offen

Der IPCC-Wert ist über eine Zweitquelle (WWF) gelesen; Wortlaut und Seite sind am Original zu bestätigen. SEC-J ist für D14 nicht bewertet.
