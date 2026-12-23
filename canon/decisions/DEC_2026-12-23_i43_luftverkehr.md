# DEC 2026-12-23: Neuer Hebel I43 Effizienter Luftverkehr (−0,12 Gt)

**Status:** gilt mit dem Merge; gemergt nach Empfehlung der Session gemäß Yokas Merge-Regel vom 2026-12-21, ohne eigene Einzelentscheidung von Yoka · **Datum:** 2026-12-23
**Auftrag:** Yoka, 2026-12-23 (Luftverkehr prüfen)
**Grundlage:** `studies/LUFTVERKEHR_2026-12-23/PRUEFUNG_LUFTVERKEHR_2026-12-23.md`
**Betroffen:** co2_master v1.22 · impact_master v2.34 · overlap_matrix (Bezug) · belege (neue Quelle `ipcc_ar6_wg3_kap12_sm_luft`) · zu_pruefen v0.6 · STATUS · LIMITATIONS #2, #16 · Hebel-Katalog v1.33 · Band 4 · Manuskript v0.2 · Bilanz-Studien

## Entscheidung

1. **I43 Effizienter Luftverkehr: −0,12 Gt** (Bandbreite −0,10 bis −0,32), Status `yaml-only`, SEC-J nicht bewertet. Umfang: sparsamste Flugzeuge je Strecke, vollere Flüge, bessere Flugführung, neue Flugzeuge. Keine Biokraftstoffe.
2. **Untere Grenze statt Mitte:** Der IPCC (AR6 WGIII Kap. 12 SM, S. 12SM-5) nennt 0,12 bis 0,32 Gt und schreibt selbst, die Annahmen seien „not very well documented“. Gössling 2026 (rund 0,10 Gt ohne neue Flugzeuge) und UNEP-CCC 2024 (0,1 Gt, 2030) liegen an der unteren Grenze. Die Wahl ist eine Setzung von Provolution.
3. **Kostenregel (< 100 USD/t):** gestützt durch gesparten Treibstoff (ICCT 2016: wirtschaftliche Technik senkt den Verbrauch neuer Flugzeuge um 25 bis 40 %). Einen Wert je Tonne nennt die Quelle nicht.
4. **Neu auf „zu prüfen“, zählt in keiner Summe:** weniger fliegen (−0,08 bis −0,33 Gt), Kondensstreifen vermeiden (−0,05 bis −0,39 Gt CO₂e), E-Kerosin (−0,01 bis −0,20 Gt).

## Folgen

| Größe | vorher | jetzt |
|---|---:|---:|
| Hebel | 59 | **60** |
| Domäne I | −2,35 | **−2,47** |
| reduktion_hart | −29,43 (51,0 %) | **−29,55 (51,2 %)** |
| CO₂ netto, Szenario B | −15,75 [−20,1; −11,8] | **−15,83 [−20,2; −11,9]** |
| CO₂ netto, Stresstest S | −2,42 | **−2,46** |
| alle Treibhausgase, brutto | −35,40 | **−35,52** |
| alle Treibhausgase netto, Szenario B | −20,1 [−24,5; −16,1] | **−20,2 [−24,6; −16,2]** |
| Prognosezeile „zu prüfen“ | −0,5 bis −3,4 | **−0,7 bis −4,3** |

## Offen

Das Wachstum des Flugverkehrs kann die Einsparung aufzehren. SEC-J und Natur-Tor für I43 fehlen. Der IPCC-Wortlaut ist noch nicht gegen das PDF bestätigt.
