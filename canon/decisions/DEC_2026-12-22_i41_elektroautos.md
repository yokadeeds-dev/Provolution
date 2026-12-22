# DEC 2026-12-22: Neuer Hebel I41 Elektroautos (−0,40 Gt)

**Status:** vorgeschlagen im Pull Request, gilt mit dem Merge nach Entscheidung von Yoka · **Datum:** 2026-12-22
**Auftrag:** Yoka, 2026-12-22 (Elektroautos prüfen)
**Grundlage:** `studies/E_PKW_2026-12-22/PRUEFUNG_E_PKW_2026-12-22.md`
**Betroffen:** co2_master v1.19 · impact_master v2.31 · overlap_matrix (Bezug) · belege (neue Quelle `owid_transport`) · STATUS · LIMITATIONS #2, #16 · Hebel-Katalog v1.30 · Band 4 · Manuskript v0.2 · Bilanz-Studien

## Entscheidung

1. **I41 Elektroautos: −0,40 Gt** (Bandbreite −0,2 bis −0,6), Status `yaml-only`, SEC-J nicht bewertet.
2. **Quelle:** IPCC AR6 WGIII Tab. 12.3, Pkw mit Elektroantrieb, 0,5 bis 0,7 Gt CO₂eq, 2030, ±50 %.
3. **Überschneidung:** 0,6 × (1 − 0,7 / 3,56) × (1 − 0,6 / 3,56) = 0,40. Abgezogen ist, was I39 und I33 an denselben Pkw schon einsparen. Nenner: 45,1 % von 7,9 Gt Verkehrs-CO₂. Die Formel ist eine Setzung von Provolution.
4. **Kostenregel (< 100 USD/t):** Der IPCC nennt „variable“. Die Regel gilt als erfüllt, gestützt durch Lam und Mercure 2022 (Lebensdauerkosten gleich um 2023 bis 2025 in Europa, China und Indien, bis 2030 in den USA). Elektrische Lkw bleiben auf „zu prüfen“, dort fehlt ein solcher Beleg.

## Folgen

| Größe | vorher | jetzt |
|---|---:|---:|
| Hebel | 56 | **57** |
| Domäne I | −1,70 | **−2,10** |
| reduktion_hart | −27,84 (48,2 %) | **−28,24 (48,9 %)** |
| CO₂ netto, Szenario B | −14,7 [−18,8; −11,0] | **−15,0 [−19,1; −11,2]** |
| CO₂ netto, Stresstest S | −1,87 | **−2,00** |
| alle Treibhausgase, brutto | −33,81 | **−34,21** |
| alle Treibhausgase netto, Szenario B | −19,1 [−23,3; −15,3] | **−19,3 [−23,6; −15,5]** |

## Offen

I39 und I33 sind untereinander nicht bereinigt (rund 0,1 Gt). SEC-J und Natur-Tor für I41 fehlen, vor allem Kobalt und Lithium. Ein großer Teil der Einsparung entsteht schon durch heutige Politik.
