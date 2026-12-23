# DEC 2026-12-23: Neuer Hebel I42 Effiziente Schifffahrt (−0,25 Gt)

**Status:** vorgeschlagen im Pull Request, gilt mit dem Merge nach Entscheidung von Yoka · **Datum:** 2026-12-23
**Auftrag:** Yoka, 2026-12-23 (Schifffahrt prüfen, mit Lieferketten, 3D-Druck und Produktion vor Ort)
**Grundlage:** `studies/SCHIFFFAHRT_2026-12-23/PRUEFUNG_SCHIFFFAHRT_2026-12-23.md`
**Betroffen:** co2_master v1.21 · impact_master v2.33 · overlap_matrix (Bezug) · belege (neue Quellen `ipcc_ar6_wg3_kap12_sm_schiff`, `oecd2025_schiff`) · STATUS · LIMITATIONS #2, #16 · Hebel-Katalog v1.32 · Band 4 · Manuskript v0.2 · Bilanz-Studien

## Entscheidung

1. **I42 Effiziente Schifffahrt: −0,25 Gt** (Bandbreite −0,19 bis −0,36), Status `yaml-only`, SEC-J nicht bewertet. Umfang: langsamere Fahrt, Routen, Windantrieb, Rumpf und Technik. Keine Biokraftstoffe.
2. **Rechnung:** 972,8 Mt CO₂ (OECD, 2024) × 39 % (IPCC AR6 WGIII Kap. 12 SM, 30 bis 56 %) × (1 − ein Drittel Biokraftstoffe) = 0,253 Gt.
3. **Nicht 0,5 Gt wie in IPCC Tab. 12.3:** Der IPCC rechnet mit 1,8 Gt Ausstoß ohne Maßnahmen. Der Bezug auf den heutigen Ausstoß ist eine Setzung von Provolution. CE Delft 2023, Weltbank 2025 und UNEP-CCC 2024 liegen im selben Bereich.
4. **Kostenregel (< 100 USD/t):** erfüllt, laut IPCC überwiegend unter 0 USD/t.
5. **B13 On-Demand-Fertigung** bleibt auf „zu prüfen“ (0 bis −0,04 Gt). B13 vermeidet Fahrten, I42 senkt den Verbrauch je Fahrt. Weil B13 nicht zählt, gibt es keine Überschneidung in der Summe.

## Folgen

| Größe | vorher | jetzt |
|---|---:|---:|
| Hebel | 58 | **59** |
| Domäne I | −2,10 | **−2,35** |
| reduktion_hart | −29,18 (50,6 %) | **−29,43 (51,0 %)** |
| CO₂ netto, Szenario B | −15,6 [−19,9; −11,7] | **−15,8 [−20,1; −11,8]** |
| CO₂ netto, Stresstest S | −2,33 | **−2,42** |
| alle Treibhausgase, brutto | −35,15 | **−35,40** |
| alle Treibhausgase netto, Szenario B | −19,9 [−24,3; −16,0] | **−20,1 [−24,5; −16,1]** |

## Offen

Rund 40 % der Seefracht sind fossile Brennstoffe; die Wirkung von C11 auf den Schiffsverkehr ist nicht beziffert. SEC-J und Natur-Tor für I42 fehlen.
