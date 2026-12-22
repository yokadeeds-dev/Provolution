# DEC 2026-12-22: Belegte Hebel aufnehmen, unbelegte als „zu prüfen“ führen

**Status:** vorgeschlagen im Pull Request, gilt mit dem Merge · **Datum:** 2026-12-22
**Auftrag:** Yoka, 2026-12-22, 07:46 Uhr (Entscheidungskarte „Welche geprüften Hebel in den Kanon aufnehmen?“, gewählt: „Alle belegten plus Prognosezeile“). Status „zu prüfen“ mit Potenzialrechnung: Yoka, 2026-12-21, 21:06 Uhr („ja“ zum Vorschlag)
**Grundlage:** Prüfung der 29 Einträge, die beim Kanon-Übergang 2026 verloren gingen (Bericht vom 2026-12-21, Projektablage, nicht im Repo)
**Betroffen:** `co2_master.yaml` v1.16 · `impact_master.yaml` v2.24 · `overlap_matrix.yaml` v1.5 · `belege.yaml` · neu `zu_pruefen.yaml` · neuer Auszug `ipcc_ar6_wg3_kap12.txt` · `_tools/check_belege.py` · Monte-Carlo, Figuren, Tabellen · STATUS · Hebel-Katalog · Band 4 · neu `canon/en/CORRIGENDUM_2026-12-22_EVIDENCED_LEVERS.md`

## Befund

1. **29 Einträge gingen verloren.** 6 davon sind belegbar, 7 stehen ohne tragfähige Zahl da, 12 sind durch bestehende Hebel abgedeckt, 4 sind keine Klimahebel.
2. **Die alten Werte halten nicht.** Mobilität −3,0, Gebäude und Wärmepumpen zusammen −2,0 Gt standen ohne Herleitung. Belegt sind 0,70 und 0,70.
3. **Aufnahmeregel dieser Prüfung:** globale Zahl für genau diese Maßnahme, Kosten unter 100 USD/t, geklärte Überschneidung.

## Rechnung

| Hebel | Wert | Spanne | Quelle | Kosten |
|---|---:|---|---|---|
| **C15 Gebäudebetrieb** | **−0,70** | 0,5–1,0 | [1] Tab. 12.4, Buildings, nur direkte Emissionen | < 100 USD/t |
| **I39 Umstieg auf ÖPNV und Rad** | **−0,70** | ±50 % | [1] Tab. 12.3: ÖPNV 0,5 + Rad und E-Bike 0,2 | < 0 USD/t |
| **D14 Agroforst** | **−0,439** | Maximum 1,040 (0,469–1,855) | [2] SI Tab. S4, S. 25, Trees in Croplands | < 100 USD/t |
| **I40 Effizienz Lkw und Bus** | **−0,40** | ±50 % | [1] Tab. 12.3, Heavy duty vehicles, fuel efficiency | < 0 USD/t |
| **D22 Ernährungswandel** | **0,0** | – | [1] Tab. 12.3: 1,7 (1,0–2,7) Gt CO₂e | keine Kostenstufe |
| **Summe** | **−2,239** | | | |

Bezugsjahr aller Werte ist 2030. **D22 mit 0,0 heißt „kein Zusatz in der CO₂-Schicht“, nicht „wirkungslos“:** [1] zählt nur vermiedene Agrarproduktion, also überwiegend Methan und Lachgas. Das steht schon in der CH₄-Schicht („Reduzierte Tierhaltung“).

### Zuordnung der alten Kennungen

Die alten Nummern sind im Kanon teils neu vergeben. Deshalb neue Nummern:

| Alter Eintrag | Neu | Anmerkung |
|---|---|---|
| C15 Gebäude-Sanierung, C14 Wärmepumpen | C15 | ein Hebel, weil [1] beides in einer Zeile rechnet; C14 ist heute Dezentrale Versorgung |
| G25 Mobilität | I39 | alter Inhalt (Routenplanung, autonome Fahrzeuge) ohne globale Zahl; Domäne G zählt nicht in die Summe |
| D14 Agroforst | D14 | Nummer war frei |
| Schwere Nutzfahrzeuge (I36) | I40 | I36 bleibt Kandidat für Naturfaser-Aufbauten, ohne Zahl |
| D18 Ernährung | D22 | D18 ist heute Urbane Landwirtschaft |

## Doppelzählung

- **C15 gegen C11:** Der Stromteil (indirekt, 1,3 Gt) liegt in C11 und zählt nicht. Neu ist nur Öl, Gas und Kohle im Gebäude.
- **C15 gegen J01:** J01 betrifft graue Emissionen und ist nicht belegt.
- **D14 gegen D16:** [2] beschränkt Trees in Croplands auf Acker mit wenig Baumbestand und trennt ihn von der Wiederbewaldung (SI Tab. S2, S. 15).
- **D14 gegen D15:** D15 nennt keine Bäume und zählt ohnehin nicht zusätzlich.
- **D-Deckel aus v1.14:** D15/D16 netto 3,368 + D14 0,439 = **3,807 < 4,1 Gt**, eingehalten.
- **I39 gegen I33:** I39 senkt Pkw-Kilometer, I33 den Verbrauch je Kilometer. Die Wechselwirkung ist klein und nicht abgezogen. I33 (−1,0) ist selbst ohne Herleitung.
- **I40 gegen I33/I34:** andere Fahrzeugklassen.

## Prognosezeile „zu prüfen“

`canon/data/zu_pruefen.yaml` führt acht Einträge, sieben mit Rechnung. Jede Eingangsgröße hat eine Quelle oder ist als `art: annahme` markiert.

> **Zu prüfen: Prognose −0,5 bis −1,8 Gt CO₂e/Jahr. Nicht Teil der Kanon-Summe.**

| Eintrag | Prognose (Gt) | Was fehlt |
|---|---|---|
| Holzbau | −0,30 bis −0,50 | Natur-Tor, Kostengrenze |
| Grüner Wasserstoff | −0,09 bis −0,45 | Abgrenzung zu B11 |
| CO₂-Abscheidung Industrie | −0,08 bis −0,36 | Kosten über 100 USD/t, B11 |
| Elektrische Lkw und Busse | −0,10 bis −0,30 | Kosten |
| Grüngürtel und Stadtbäume | 0 bis −0,11 | Überschneidung mit D16 |
| Hanf auf belasteten Böden | 0 bis −0,05 | Verbleib der Biomasse |
| Tempo-Assistent (I35) | +0,07 bis −0,06 | Vorzeichen unsicher |
| Resiliente Städte | keine Zahl | Anpassung, keine Minderung |

- **Regel:** Diese Zahlen zählen nie in `reduktion_hart`, nie in die Monte-Carlo-Rechnung, nie in eine Headline.
- **Technisch abgesichert:** `check_belege.py` bricht ab, wenn ein Eintrag im Kanon einen Wert trägt, eine Eingangsgröße keine Herkunft hat oder die Rechnung nicht aufgeht (Fehlfälle 13 bis 15).
- **Weg in den Kanon:** Beleg in `belege.yaml` und eigene Entscheidung.

## Folgen

| Wert | vorher | **neu** |
|---|---:|---:|
| Domäne C | −11,04 | **−11,74** |
| Domäne D | −7,51 | **−7,95** |
| Domäne I | −1,0 | **−2,10** |
| CO₂-Potenzial (reduktion_hart) = Gesamtpotenzial | −30,30 | **−32,54** |
| Anteil an 57,7 Gt | 52,5 % | **56,4 %** |
| CO₂ netto B (Monte-Carlo) | −16,3 [−20,7 … −12,3] | **−17,7 [−22,5 … −13,4]** |
| CO₂ netto A / C / S | −12,2 / −23,1 / −2,72 | **−13,4 / −24,9 / −3,50** |
| alle Treibhausgase brutto | −44,15 | **−46,39** |
| alle Treibhausgase netto B | −26,9 [−31,6 … −22,5] | **−28,3 [−33,3 … −23,7]** |
| Senken-Anteil an Schicht 1 | 4,3 Gt (14,3 %) | **4,8 Gt (14,6 %)** |
| Hebel im Kanon | 51 | **56** |
| belegte Kanon-Werte (belege.yaml) | 13 | **17** |

Gegen ein Primär-PDF geprüft sind jetzt 12,11 + 0,439 (D14) = **12,55 Gt**, rund **39 %** von 32,54. Gegen einen Auszug belegt, PDF-Abgleich ausstehend: C11 (11,04) und die drei IPCC-Werte (1,80).

S, E, C, J und SEC-J bleiben unverändert. Die fünf neuen Hebel haben keinen SEC-J-Eintrag.

## Offen

1. **SEC-J und Natur-Tor** sind für keinen der fünf neuen Hebel geprüft.
2. **IPCC-Wortlaut:** aus der HTML-Fassung gelesen, das PDF fehlt noch (`pdf_sha256: null`).
3. **IPCC warnt vor dem Addieren.** Zu Tab. 12.3 steht: „potentials within and across sectors cannot be summed“ [1]. Die Überschneidungen oben sind einzeln geprüft, eine gemeinsame Modellrechnung fehlt. Die Summe bleibt ein gescreentes Potenzial.
4. **Unsicherste Werte:** I39 und I40 mit ±50 %.
5. **Bezugsjahr:** 2030, der Kanon-Horizont ist 2025–2050.
6. **Lachgas-Schicht zu groß:** Die N₂O-Schicht (−5,77 Gt CO₂e) liegt etwa doppelt so hoch wie alle menschengemachten N₂O-Emissionen (6,7 Tg N, rund 2,87 Gt CO₂e, 2020 [3]). Das betrifft alle Treibhausgas-Summen, nicht die CO₂-Summe. Eigene Entscheidung nötig, hier nicht geändert.

## Quellen

1. IPCC (2022): AR6 WGIII, Kapitel 12, Tabellen 12.3 und 12.4. https://www.ipcc.ch/report/ar6/wg3/chapter/chapter-12/. Gelesen: Tabellenzellen der HTML-Fassung, Auszug in `canon/belege/auszuege/ipcc_ar6_wg3_kap12.txt`.
2. Griscom, B. W. et al. (2017): Natural climate solutions. *PNAS* 114(44), 11645–11650. https://doi.org/10.1073/pnas.1710465114. Gelesen: SI Appendix, Tab. S2 und S4 (PDF von Yoka, SHA-256 852c10f8…).
3. Tian, H. et al. (2024): Global nitrous oxide budget (1980–2020). *Earth System Science Data* 16, 2543–2604. https://doi.org/10.5194/essd-16-2543-2024.
