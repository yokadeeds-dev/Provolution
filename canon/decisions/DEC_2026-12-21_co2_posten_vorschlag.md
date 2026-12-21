# DEC 2026-12-21: Weitere CO₂-Posten (B07 Kreislauf, J01 Gebäude, C-2026-008 Präzisionsfermentation, I34, weiche Vermeidungen)

**Datum:** 2026-12-21
**Status:** ENTSCHIEDEN, Option A (Yoka, Entscheidungskarte „A: Streng, nur Belegtes zählt“, 2026-12-21). Umgesetzt im selben PR; gilt mit dem Merge durch Yoka.
**Auftrag:** Yoka, „dann prüfe weitere CO2 Posten“, 2026-12-21 (offene Posten laut `canon/en/CORRIGENDUM_2026-12-20_INDIRECT_DOMAINS.md` §3)
**Betrifft:** `canon/data/co2_master.yaml` v1.11, `impact_master.yaml`, `studies/CO2_BILANZ_2026-05-28/monte_carlo.py` (Schicht 2/3), `canon/STATUS.md`
**Nachrechnung:** `studies/CO2_POSTEN_2026-12-21/mc_varianten.py` (gleiche Methode und Zufallsfolge wie `monte_carlo.py`; die Kontrollzeile gibt die heutigen Werte exakt wieder)

## 0. Umsetzung

| Kennzahl (Gt pro Jahr) | vorher | **jetzt** |
|---|---:|---:|
| direkte Summe, brutto | −40,32 | **−29,22** |
| Anteil an 57,7 Gt | 69,9 % | **50,6 %** |
| Gesamtpotenzial (mit weicher Vermeidung) | −68,82 | **−29,22** |
| realistisch netto, Szenario B | −31,6 [−38,8 bis −25,1] | **−15,6 [−19,9 bis −11,7]** |
| Stresstest, halbe Umsetzung | −8,5 | **−2,35** |
| alle Treibhausgase, brutto | −52,17 | **−43,07** |
| alle Treibhausgase, netto B | −40,6 [−48,1 bis −33,9] | **−26,2 [−30,8 bis −22,0]** |

- **Daten:** `co2_master.yaml` v1.12, `impact_master.yaml` v2.19, `overlap_matrix.yaml` v1.2. Nicht belegte CO₂-Werte stehen als `null` (J01, I34, C-2026-008) und in `gesamt.unbelegt_nicht_addiert`; Domäne J hat `zaehlt_in_summe: false`, `grund_nicht_addiert: unbelegt`. Das Prüfskript rechnet das nach.
- **Korrektur gegenüber dem Vorschlag (B10):** Der B10-Wert (−2,0) ist laut Band 4 und `overlap_matrix.yaml` vermiedenes Deponie-Methan, kein Material-CO₂. Er gehört deshalb in die CH₄-Schicht B, wo er schon steht, und nicht in B07. Die CO₂-Zahl von Option A ändert sich dadurch nicht (Domäne B −9,8). Der Gas-Overlap B10 fällt von 2,0 auf 0, die Treibhausgas-Summe bleibt dadurch richtig.
- **Netto-Modell:** `monte_carlo.py` Schicht 2 = −0,5 / −0,9 / −1,25, Schicht 3 = 0. Alle Figuren, CSV-Tabellen, Input-Sensitivität und Sankey neu erzeugt.
- **Korrekturnotiz:** `canon/en/CORRIGENDUM_2026-12-21_FURTHER_CO2_ITEMS.md`.

Die folgenden Abschnitte sind der Vorschlag, wie er zur Entscheidung vorlag.

## Kurz

Keiner der fünf Posten ist in der jetzigen Höhe belegt. Drei Befunde wiegen schwer:

| Posten | heute | Befund | Vorschlag (Option A) |
|---|---:|---|---:|
| B07 Kreislauf | −23 brutto, Domäne B −14,6 | Quelle meint Gesamtanteil, nicht Einsparung; belegte Zahl für Material: −3,7 | B07 −3,7; Domäne B **−9,8** |
| J01 Gebäude | −3,0 | größer als die gesamten grauen Emissionen aus Zement und Stahl in Gebäuden (rund 2,2); überlappt mit B07 und C11 | **?** (nicht addiert) |
| C-2026-008 Präzisionsfermentation | −3,0 | −2,0 liegt über der gesamten Milchwirtschaft; meist Methan, das schon in der CH₄-Schicht zählt | **?** (nicht addiert) |
| I34 Leichte Nutzfahrzeuge | −0,3 | Rechenfehler im Stub: 10 % von −1,0 sind −0,1; I33 selbst ohne Herleitung | **?** (nicht addiert) |
| weiche Vermeidung | −28,5 | seit Januar 2026 ohne Herleitung; geht nicht in den Netto-Wert ein, aber in die Schlagzeile −68,82 | **streichen** |
| Schicht 2/3 im Netto-Modell | −6,0 / −7,6 | Doppelzählungen und Umrechnungen von Geld in CO₂ | **−0,9 / 0** |

Folge (Median Szenario B, CO₂ netto): **−31,6 → −15,6 Gt (27,1 % von 57,7 Gt)**. Das ist der größte Einschnitt bisher. Er ändert die Kernaussage des Projekts. Darum entscheidet Yoka.

## 1. B07 Kreislaufwirtschaft (−23 Gt brutto)

**Herkunft im Kanon:** Band 4 §B07: „CO₂-Emissionen 45 % von globalem Total“ und „CO₂-Emissionen −45 % (23 Gt/Jahr)“. Eine Rechnung fehlt.

**Was die Quellen sagen:**
- **Ellen MacArthur Foundation 2019, *Completing the Picture*:** 45 % der Emissionen entstehen bei der Herstellung von Produkten. Das ist der Gesamtanteil, nicht das Einsparpotenzial. Das Potenzial beziffert der Bericht auf **9,3 Gt CO₂e im Jahr 2050**: **3,7 Gt** bei Zement, Stahl, Kunststoff und Aluminium (−40 %, S. 24–25) und **5,6 Gt** im Ernährungssystem (−49 %, S. 36). [Bericht](https://circulareconomy.europa.eu/platform/sites/default/files/emf_completing_the_picture.pdf)
- **Circle Economy, *Circularity Gap Report 2021*:** 22,8 Gt (39 %) gegenüber 2019. Die Zahl deckt sich mit −23, umfasst aber Wohnen, Mobilität und Ernährung, also Bereiche, die Provolution in J, I und D getrennt zählt. [WEF-Zusammenfassung](https://www.weforum.org/stories/2021/02/circularity-gap-report-2021-strategies-climate-breakdown/)

**Bewertung:** Welche der beiden Quellen hinter −23 steht, lässt sich nicht mehr klären. Beide Lesarten zählen doppelt (CGR: J/I/D; EMF: Ernährungsteil in D). Belegt und überschneidungsarm ist nur der Materialteil: **−3,7 Gt**, Zielwert 2050, kein Jahresmittel 2025–2050 (eher zu hoch als zu niedrig).

**Domäne B:** Die „Bereinigung“ von −31,6 (Summe der Einzelwerte) auf −14,6 ist nirgends gerechnet. Mit B07 −3,7 gilt:
- **B09 Materialfluss-Steuerung (−0,5):** laut Kanon „indirekt (Tracking enables andere Hebel)“. Nach der Regel vom 20.12. (A, E–H) nicht addieren.
- **B10 Abfall-zu-Ressource (−2,0):** Recycling von Material liegt im Umfang von EMF 3,7. Nicht zusätzlich addieren. *(Nachtrag bei der Umsetzung: Der Wert selbst ist Deponie-Methan und steht schon in der CH₄-Schicht, siehe Abschnitt 0.)*
- Rest: B07 3,7 + B08 1,5 + B11 1,8 + B12 2,5 + B13 0,3 = **−9,8**.
- **Nicht geprüft:** die Werte von B08, B11, B12 und B13 selbst. B11 und B12 haben in Band 4 v4.2 keinen eigenen Abschnitt.

## 2. J01 Kreislauf-Gebäude (−3,0 Gt)

**Herkunft:** Stub: „Gebäude & Bau ~14 Gt … konservative Schätzung J01 ~3,0 Gt“. Ohne Rechnung.

**Was die Quellen sagen:**
- **IPCC AR6 WGIII, Kap. 9 (2022):** Gebäude 2019: **12 Gt CO₂-eq**; 57 % indirekt (Strom, Wärme), 24 % direkt, **18 % Zement und Stahl** für den Bau (also rund 2,2 Gt). Gesamtpotenzial des Sektors 2050: **mindestens 8,2 Gt**, 61 % der Basislinie, einschließlich Effizienz und erneuerbarer Energie. [Kapitel 9](https://www.ipcc.ch/report/ar6/wg3/chapter/chapter-9/)
- **GlobalABC/UNEP, Global Status Report 2025–2026:** rund 37 % der globalen CO₂-Emissionen (Bau und Betrieb). [Kernaussagen](https://globalabc.org/sites/default/files/resources/2026-05/key-messages-global-status-report-building-construction.pdf)
- Der Stub nennt 38 % der Treibhausgase. Das ist ein Anteil an den CO₂-Emissionen aus Energie und Prozessen, nicht an allen Treibhausgasen.

**Bewertung:** J01 zielt auf graue Emissionen (Embodied-Carbon-Limit, Hanf-Baustoffe, Urban Mining). Deren gesamte Menge aus Zement und Stahl liegt bei rund 2,2 Gt. −3,0 übersteigt das. Zement und Stahl stecken zugleich in B07 (EMF) und B11. Der Betrieb gehört über Strom und Wärme zu C11. Eine Rechnung für den Zusatzbeitrag von J01 liegt nicht vor. **Vorschlag: „?“** mit der Obergrenze 2,2 Gt im Kommentar.

## 3. C-2026-008 Präzisionsfermentation + Hanf-Kaskade (−3,0 Gt)

**Herkunft:** Community-Eintrag: „PF-Protein −2,0 + Hanf-Kaskade additive −1,0“. Ohne Rechnung.

**Was die Quellen sagen:**
- **FAO/GDP 2018:** Milchviehsektor 2015: **1.711,8 Mt CO₂-eq** (alle Gase). [Bericht](https://www.dairysustainabilityframework.org/wp-content/uploads/2022/06/Climate-Change-and-the-Global-Dairy-Cattle-Sector.pdf)
- **FAO, Gerber et al. 2013:** Tierhaltung insgesamt 7,1 Gt CO₂-eq; **44 % CH₄, 29 % N₂O, 27 % CO₂**. [Kapitel 3](https://fao.org/4/i3437e/i3437e03.pdf)
- **Ökobilanz 2026 (Int J LCA, doi 10.1007/s11367-026-02765-3):** PF-Getränk im EU-Strommix **40 % weniger** Emissionen als Kuhmilch, im polnischen Kohlestrommix nur 10 % weniger. (Nur über eine Fachpresse-Zusammenfassung gelesen.)
- **Humpenöder et al. 2022, Nature:** Mikrobielles Protein (Biomasse-Fermentation, nicht Präzisionsfermentation) ersetzt 20 % Wiederkäuerfleisch bis 2050 und halbiert etwa Entwaldung und deren CO₂. [doi 10.1038/s41586-022-04629-w](https://doi.org/10.1038/s41586-022-04629-w)

**Bewertung:**
- −2,0 Gt liegt über den Emissionen der gesamten Milchwirtschaft. Selbst vollständiger Ersatz mit 40 % Vorteil ergäbe rund 0,7 Gt CO₂-eq, davon der größte Teil Methan und Lachgas.
- **Doppelzählung:** Die CH₄-Schicht D (−3,09 Gt) enthält schon „Reduzierte Tierhaltung“. `overlap_matrix.yaml` hält fest, dass kein CO₂-Hebel diesen Effekt abdeckt. C-2026-008 tut es aber.
- Die CO₂-Anteile (Entwaldung, Energie) lassen sich mit der Gas-Verteilung der Tierhaltung grob auf **höchstens rund 0,46 Gt** schätzen (27 % von 1,71). Das ist eine Übertragung, kein Wert für Milch.
- **Hanf-Kaskade −1,0:** ohne Rechnung; überlappt D17, B08 und J01 (Hempcrete).
- **Vorschlag: „?“**, Obergrenze im Kommentar.

## 4. I34 Kreislauf-LNF (−0,3 Gt)

- Stub: „Global ~10 % der PKW-Effekte realistisch → ~0,3 Gt“. **10 % von I33 (−1,0) sind −0,1**, nicht −0,3. Rechenfehler.
- I33 (−1,0) hat selbst keine Herleitung im Konzept-Dokument.
- Eine globale Zahl für die Emissionen leichter Nutzfahrzeuge fand sich in frei lesbaren Quellen nicht. Der ICCT nennt nur die Summe für alle Straßenfahrzeuge (8,3 Gt CO₂ well-to-wheel 2020). [ICCT 2022](https://theicct.org/wp-content/uploads/2022/03/Accelerated-ZEV-transition-wp-final.pdf)
- **Vorschlag: „?“**, mit dem Hinweis auf den Rechenfehler. I33 als nächsten Prüfposten vormerken.

## 5. Weiche Vermeidungen (−28,5 Gt) und Schicht 2/3

**−28,5:** steht seit `co2_master.yaml` v1.1 (24.01.2026) unverändert, ohne Rechnung. Die Bilanzstudie vom 28.05. kommt für Schicht 2 auf −3,2 / −6,0 / −8,0. Die Netto-Rechnung nutzt −28,5 nicht. Die Zahl steckt nur in der Schlagzeile „−68,82 Gt Gesamtpotenzial (119 %)“. **Vorschlag: streichen**; `total_potenzial` = direkte Summe.

**Schicht 2 und 3 (`monte_carlo.py`, aus `CO2_BILANZ_KOMPLETT.md` §3–4)** fließen in alle Netto-Werte ein. Die Posten im Einzelnen:

| Posten | Mittel | Befund | Vorschlag |
|---|---:|---|---|
| 3.1 Plastik-Vorkette | −1,0 | B08 begründet sich mit „3,4 % globaler CO₂“ der Kunststoffe; dieser Anteil umfasst nach üblicher Lesart die Herstellung samt Vorkette (in Band 4 nicht ausgeführt) | streichen (doppelt) |
| 3.2 Material-Vorketten | −3,0 | EMF 3,7 Gt umfasst die Primärproduktion schon | streichen (doppelt) |
| 3.3 Klimaanlagen durch Hempcrete | −0,3 | hängt an J01, das selbst „?“ wird | streichen |
| 3.4 Containerschiffe (B13) | −0,03 | klein, eigene Herleitung | behalten |
| 3.5 Verkehrsfluss Tempolimit | −0,2 | Tempolimit ist Baustein von I33 | streichen (doppelt) |
| 3.6 Agrochemie-Vorketten | −0,6 | Herstellung, nicht Feld; D15 ist reine Bodenbindung | behalten, Quellen prüfen |
| 3.7 Plastik-Verbrennung | −0,3 | Ende des Lebenswegs, nicht in B08 | behalten, Quellen prüfen |
| 3.8 Strafverfolgung | −0,02 | ohne Rechnung | streichen |
| 3.9 Geopolitik/Militär | −0,5 | ohne Rechnung | streichen |
| 4.1 Wald nach Hanf | −1,5 | 100–500 Mio. ha ohne Quelle; Hanf-Fläche in D17 sind 50 Mio. ha | streichen |
| 4.2 Mikroklima | −1,0 | laut Studie selbst „schwer zu quantifizieren“ | streichen |
| 4.3 Gesundheitswesen | −0,6 | rechnet Kosten in CO₂ um | streichen |
| 4.4 Verhaltens-Multiplikator Bildung | −4,0 | Domäne E ist seit 20.12. als indirekt aus der Summe genommen; hier käme sie zurück | streichen (doppelt) |
| 4.5 Resilienz | −0,5 | rechnet „2 % BIP“ in CO₂ um | streichen |

Neu: Schicht 2 = −0,5 / −0,9 / −1,25 (3.4 + 3.6 + 3.7), Schicht 3 = 0.

## 6. Wirkung der Optionen (Monte Carlo, N = 10.000, seed 42)

Median netto CO₂ [90 %-Intervall], Gt pro Jahr; Anteil an 57,7 Gt.

| Variante | direkte Summe | A konservativ | **B Erwartung** | C optimistisch | Stresstest |
|---|---:|---:|---:|---:|---:|
| heute | −40,32 | −21,1 | **−31,6 [−38,8; −25,1] (54,7 %)** | −46,8 (81,2 %) | −8,5 |
| nur Schicht 2/3 bereinigt | −40,32 | −17,7 | **−22,7 (39,3 %)** | −30,9 | −6,2 |
| **Option A, streng** | −29,22 | −11,6 | **−15,6 [−19,9; −11,7] (27,1 %)** | −22,3 (38,6 %) | −2,3 |
| Option B, Obergrenzen | −33,98 | −14,2 | **−18,6 (32,3 %)** | −26,0 | −4,0 |

- **Option A (empfohlen):** Werte wie in „Kurz“. Was nicht belegt ist, zählt nicht (wie die E-Methode vom 19.12.).
- **Option B:** wie A, aber die Obergrenzen werden als Werte gezählt und so markiert: J01 −2,2, C-2026-008 −0,46, I34 −0,1, Domäne B −11,8 (nur B09 heraus). Zählt sicher zu viel, weil Obergrenzen keine Erwartungswerte sind.
- **Option C:** Nur Rechenfehler und −28,5 korrigieren, alles andere als offen markieren. Netto bliebe fast bei −31,6, die bekannten Doppelzählungen blieben drin.

Die Treibhausgas-Werte (`ghg_monte_carlo.py`) ändern sich mit; sie werden bei der Umsetzung neu gerechnet.

## 7. Grenzen dieser Prüfung

- Quellen wurden über Abruf und Suche gelesen, nicht alle als Volltext. Wörtlich geprüft: EMF (3,7 / 5,6 / 9,3 Gt), IPCC Kap. 9 (12 Gt, 18 %, 8,2 Gt), FAO (1.711,8 Mt; 44/29/27 %), ICCT (8,3 Gt). Die LCA 2026 nur aus einer Fachpresse-Zusammenfassung.
- Die Zahlen in Schicht 2 (3.4, 3.6, 3.7) sind aus der Bilanzstudie übernommen und nicht neu belegt.
- Nicht geprüft: B08, B11, B12, B13, C11–C14, D15, D16, I33. Sie bleiben, wie sie sind.
