# DEC 2026-12-22: B12 Nachhaltige Biomasse ist nicht belegt

**Status:** vorgeschlagen im Pull Request, gilt mit dem Merge nach Entscheidung von Yoka · **Datum:** 2026-12-22
**Auftrag:** Yoka, 2026-12-22 (B12 prüfen, samt Überschneidung mit B11)
**Grundlage:** `studies/B12_BIOMASSE_2026-12-22/PRUEFUNG_B12_2026-12-22.md`
**Betroffen:** co2_master v1.17 · impact_master v2.26 · overlap_matrix · zu_pruefen · belege · STATUS · Hebel-Katalog · Manuskript v0.2 · Bilanz-Studien

## Entscheidung

1. **B12: −2,5 → `null`** (nicht belegt, nicht addiert), wie zuvor J01, I34 und C-2026-008.
2. **Neuer Eintrag** in `zu_pruefen.yaml`, ohne Zahl.
3. **B11/B12:** Biomasse als Brennstoff der Industrie zählt nur in B11.

## Begründung

- Keine Herleitung, kein Konzept, keine Angabe zur Herkunft der Biomasse.
- Biostrom liegt in C11. Biokraftstoffe für Fahrzeuge und BECCS sind laut `LEVER_SELECTION.md` keine Hebel.

## Folgen

| Größe | vorher | jetzt |
|---|---:|---:|
| Domäne B | −9,8 | **−7,3** |
| reduktion_hart | −32,54 (56,4 %) | **−30,04 (52,1 %)** |
| CO₂ netto, Szenario B | −17,7 [−22,5; −13,4] | **−16,1 [−20,5; −12,2]** |
| CO₂ netto, Stresstest S | −3,50 | **−2,63** |
| alle Treibhausgase, brutto | −46,39 | **−43,89** |
| alle Treibhausgase netto, Szenario B | −28,3 [−33,3; −23,7] | **−26,7 [−31,4; −22,4]** |

## Unverändert

56 Hebel, SEC-J, Prognosezeile, Gas-Schichten. Die Methanmenge „Biomasse (B12): vermiedene Deponierung“ (0,70 Gt CO₂eq) ist nicht geprüft.
