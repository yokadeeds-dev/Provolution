# DEC 2026-12-20: Belegprüfung von S, C und den Community-Einträgen

**Status:** ✅ ENTSCHIEDEN am 2026-12-20: **Option A** für S und C, Community-Einträge auf `?`, CO₂-Nebenbefund als eigener Auftrag (Yoka, Entscheidungskarte „Ja, alle drei (1A 2A 3A)“). Umgesetzt in `impact_master.yaml` v2.17. Kein CO₂-Wert ist geändert.
**Auftrag:** Yoka, 2026-12-20 („weiter“ zu den offenen Punkten nach der E-Methode)
**Maßstab:** Skala aus `studies/SECJ_INDEPENDENT_TEST_2026-10-14/RUBRIC.md`, Belegregel wie bei E (`DEC_2026-12-19_E_methode`)
**Einzelbefunde mit Quellen:** `studies/SC_BELEGE_2026-12-20/` (fünf Dateien, die ersten vier mit 102 DOIs)

## Entscheidung: die Regel

S und C sind wie E Experten-Urteile auf den fünf Ankerstufen der Skala (0 / 0,25 / 0,50 / 0,75 / 1,00). Sie zählen nur mit Beleg, sonst `?`. `?` heißt „nicht belegt“, nicht „schlecht“.

**S (reicht die Wirkung?)** bekommt einen Wert, wenn alles zutrifft:

1. Die Größe des Problems, wie Band 4 es nennt, und der Beitrag des Hebels sind beide belegt, sodass ein Verhältnis entsteht.
2. Die Quelle betrifft den Hauptteil des Hebels.
3. Die Zahl wurde in der Quelle gelesen, nicht nur in einem Suchauszug.
4. Es gibt keine gleich starke Gegenquelle, und die Spanne reicht nicht über mehr als zwei benachbarte Stufen.

Der Wert ist die Stufe, die dem Verhältnis am nächsten liegt. 1,00 nur, wenn das Ziel voll erreicht wird.

**C (verträgt es sich?)** richtet sich nach dem schwersten belegten Konflikt eines tragenden Bausteins. Die Quelle muss erkennen lassen, wie schwer er ist und ob er lösbar ist. 0,75 und 1,00 brauchen eine Quelle, die den ganzen Hebel abdeckt; keine Konflikte gefunden zu haben reicht nicht.

Die alten Werte waren kein Ausgangspunkt. Alle neuen Werte sind KI-gestützte Vorschläge für das Autoren-Urteil und bis zum unabhängigen Test Selbstbewertung.

## Neue Werte

| Hebel | S alt → neu | C alt → neu | Grund |
|---|---|---|---|
| B08 | 0,92 → ? | 0,92 → **0,50** | Ackerfläche und Ökosysteme gegen Treibhausgase |
| B11 | 0,95 → ? | 0,90 → **0,50** | sauberer Strom, Schrott und CO₂-Speicher knapp |
| B13 | 0,88 → ? | 0,95 → **0,50** | Massenfertigung braucht meist mehr Energie |
| C11 | 0,95 → **0,75** | 0,92 → **0,50** | 80 % Ziel gegen fast 90 % Bedarf: große Teile, kleine Lücke. C: Rohstoffe und Schutzgebiete sind ernste, aber lösbare Konflikte |
| C12 | 0,88 → **0,25** | 0,90 → **0,50** | 3 TWh sind 19 bis 25 % des Bedarfs |
| D16 | 0,92 → ? | 0,86 → **0,50** | Aufforstung konkurriert mit Landwirtschaft |
| D18 | 0,85 → ? | 0,92 → **0,50** | vertikale Farmen brauchen viel Strom |
| D19 | 0,85 → **0,00** | 0,86 → **0,25** | 0,002 % der Industrieemissionen. C: meist mehr Energie hinein als heraus |
| H30 | 0,95 → ? | 0,90 → **0,50** | Subventionsabbau und CO₂-Preis treffen Haushalte ungleich |
| H32 | 0,90 → **0,25** | 0,88 → ? | ohne Sanktionen wirken internationale Verträge meist nicht |
| I35 | 0,90 → **0,50** | 0,90 → ? | Unfälle −36 bis −59 %, also etwa die Hälfte |
| J01 | 0,90 → ? | 1,00 → **0,50** | Flächenbedarf für Holzbau |
| K01 | 0,95 → ? | 0,95 → **0,50** | Landrechte und Garnelenteiche |
| K04 | 0,90 → ? | 0,95 → **0,50** | Agrarland geht bei Deichrückverlegung verloren |

Alle übrigen 29 Hebel: S und C `?`.

| Kennzahl | vorher | jetzt |
|---|---:|---:|
| Hebel mit belegtem S / E / C | 43 / 5 / 43 geführt, S und C ohne Beleg | **5 / 5 / 12** von 43 |
| Hebel mit SEC-J | 5 | **1** |
| C11 | 0,88 | **0,69** |
| D16 · K01 · K02 · K04 | 0,85 · 0,83 · 0,70 · 0,69 | nicht berechenbar |
| C11, drei Achsen (EN Band 4) | 0,87 | **0,70** |

**Knappe Entscheidungen:**

- **D16, S = `?`:** Mit den 5 Gt aus Band 4 ergäbe sich 0,56 bis 0,71. Die belegte Spanne von 2 bis 5,1 Gt gegen 7 bis 9 Gt Bedarf reicht aber über drei Stufen (0,22 bis 0,73). Fuss et al. warnen außerdem davor, die Einzelpotenziale zu addieren. Würde man nur die 5 Gt gelten lassen, hätte D16 S 0,50 oder 0,75 und einen SEC-J von 0,62 bis 0,69.
- **K01, S = `?`:** Kartierte Flächen ergeben 0,04 bis 0,23, hohe Schätzungen 0,64 bis über 1.
- **K02:** Verlust und wiederherstellbare Fläche passen in den Quellen nicht zusammen; für C ist der Beleg zu dünn.
- **K04, S = `?`:** Spanne 0,04 bis über 1.
- **B07, S = `?`:** 22,8 Gt (Circle Economy) gegen rund 1,4 Gt aus dem IPCC-Bericht, kein Ausgleich möglich.
- **B12, C = `?`:** Wie schwer der Konflikt ist, hängt an der Biomasse-Menge, und die legt der Kanon nicht fest. Höchstens 0,50.
- **D17, J01, I34, S = `?`:** Der CO₂-Wert selbst ist ungeklärt (siehe Nebenbefund).

**Quellen je Wert:**

- **C11 S:** IEA Net Zero by 2050 (2021): fast 90 % Erneuerbare im Strom 2050 nötig, C11 zielt auf 80 %
- **C12 S:** IRENA 2017: Bedarf 11.89-15.72 TWh bis 2030 (mit E-Autos), C12 zielt auf 3 TWh
- **D19 S:** IPCC AR6 WGIII Kap. 11: Industrie 14.1 Gt direkt, D19 0.27 Mt brutto
- **H32 S:** Hoffman et al. 2022, doi 10.1073/pnas.2122854119; Nordhaus 2015, doi 10.1257/aer.15000001: Verträge ohne Sanktionen verfehlen meist ihre Wirkung
- **I35 S:** Carsten & Tate 2005, doi 10.1016/j.aap.2004.02.007: -36 % Unfälle mit Verletzten, -48 % schwere, -59 % tödliche (Modell)
- **B08 C:** Escobar et al. 2018, doi 10.1088/1748-9326/aaeafb; Erradhouani et al. 2026, doi 10.1038/s41467-026-69016-9: Landnutzung und Ökosystemschäden; Reststoffe entlasten (Zheng & Suh 2019)
- **B11 C:** IEA Iron and Steel Roadmap: +720 TWh Strom; Watari et al. 2024, doi 10.1098/rsta.2023.0233: CO₂-Speicher, sauberer Strom und Schrott knapp
- **B13 C:** Jung et al. 2023, doi 10.1021/acs.est.2c04927: Vorteil meist nur unter rund 1000 Stück/Jahr; Kellens et al. 2017, doi 10.1111/jiec.12629
- **C11 C:** Wang et al. 2023, doi 10.1016/j.joule.2023.01.001; Sonter et al. 2020, doi 10.1038/s41467-020-17928-5; Rehbein et al. 2020, doi 10.1111/gcb.15067: Rohstoffe und Schutzgebiete; lösbar laut IPCC AR6 WGIII SPM C.4.3
- **C12 C:** Schomberg et al. 2021, doi 10.1038/s43247-020-00080-9; Graham et al. 2021, doi 10.3390/su132011274: Wasser und Lithiumabbau; Knappheit unwahrscheinlich (IRENA 2017)
- **D16 C:** Fuss et al. 2018, doi 10.1088/1748-9326/aabf9f; State of CDR 2024, Kap. 8: Aufforstung konkurriert mit Landwirtschaft, mit Landplanung minderbar; bei voller Nutzung schwer
- **D18 C:** Blom et al. 2022, doi 10.1016/j.jclepro.2022.134443: Strombedarf vertikaler Farmen, Fußabdruck 2.3- bis 16.7-fach; gilt nicht für Gärten
- **D19 C:** Sevigné-Itoiz et al. 2012, doi 10.1016/j.biombioe.2012.01.026; Wilson et al. 2020, doi 10.1007/s12155-020-10178-9: Photobioreaktoren meist mit negativer Energiebilanz
- **H30 C:** Jewell et al. 2018 nach Carbon Brief; Ohlendorf et al. 2021, doi 10.1007/s10640-020-00521-1: Verteilungskonflikte, mit Ausgleich lösbar
- **J01 C:** Mishra et al. 2022, doi 10.1038/s41467-022-32244-w: Holzbauten für 90 % der neuen Stadtbevölkerung brauchen bis 2100 bis zu 149 Mio ha mehr Plantagen und mehr Holz aus ungeschützten Naturwäldern; mit starker Steuerung lösbar
- **K01 C:** Friess et al. 2024, doi 10.1017/cft.2024.9: Landrechte und Garnelenteiche, mit Leitlinien und Beispielen überwindbar
- **K04 C:** Schuerch et al. 2022, doi 10.5194/nhess-22-2879-2022; EEA Climate-ADAPT: Agrarland durch Deichrückverlegung, mit gemeinsamer Planung lösbar

## Befund der Prüfung (Werte bis 2026-12-20)

Geprüft sind S und C der 43 Hebel mit vergebenen Werten. **Kein einziger Wert ist voll belegt.**

| | belegt | teilweise | kein Beleg | Quelle dagegen |
|---|---:|---:|---:|---:|
| **S** | 0 | 23 | 6 | 14 |
| **C** | 0 | 16 | 15 | 12 |

- „dagegen“ heißt: Eine Quelle widerspricht der Höhe des Werts oder der Wirkung dahinter. Es heißt nicht, dass der Hebel nichts taugt.
- „kein Beleg“ heißt: in dieser Schnellrecherche nichts gefunden.
- Keine Quelle misst S oder C selbst. Die Einstufung ist ein KI-gestütztes Urteil.

## Warum die Werte nicht tragen

1. **S hat keinen Maßstab.** S soll Wirkung geteilt durch Mindestwirkung (`W_min`) sein. Für keinen Hebel ist `W_min` begründet, bei mehreren fehlt die Zahl. Außerdem folgen die Werte der Formel nicht: Wer `W_min` erreicht, müsste 1,00 bekommen, geführt werden 0,83 bis 0,95.
2. **C ist nur intern begründet.** Band 4 nennt als Nachweis fast immer andere Hebel („kompatibel mit …“). Bekannte Zielkonflikte aus der Literatur fehlen, etwa Fläche, Artenvielfalt, Rohstoffe und Rebound.
3. **Mehrere Größen sind nicht messbar.** „Objektivität +55 %“, „Gerechtigkeits-Index“ und „Kultur-Index“ haben weder Definition noch Messverfahren.
4. **S wurde nicht nachgezogen.** Nach den CO₂-Korrekturen bei K01 bis K04 und D19 blieb S unverändert, bei D19 trotz 99,9 % weniger Menge.

## Tabelle

| Hebel | S | Status S | C | Status C | Kern |
|---|---:|---|---:|---|---|
| A01 | 0,95 | kein beleg | 0,95 | kein beleg | „Objektivität +55 %“ hat keine definierte Messgröße; Wirkung solcher Verfahren auf Entscheidungen gilt als Forschungslücke. |
| A02 | 0,90 | teilweise | 1,00 | kein beleg | Visualisierung kann Entscheidungen verbessern, aber ohne Größenordnung für „Transparenz +45 %“. |
| A03 | 0,85 | kein beleg | 0,90 | kein beleg | Meta-Analyse zu IT-Projekten findet sehr wenig empirische Belege; „Fehlschläge −40 %“ ist nicht gestützt. |
| A04 | 0,83 | teilweise | 0,85 | kein beleg | Ein Experiment zeigt bessere Entscheidungen, nicht „Robustheit 40→90 %“. |
| A05 | 0,90 | kein beleg | 0,90 | kein beleg | Dass viele Piloten versanden, ist belegt; 95 % Erfolg durch ein Rahmenwerk nicht. |
| A06 | 0,88 | kein beleg | 0,88 | kein beleg | Für 30→95 % Skalierungserfolg keine Quelle; Effekte sind im großen Maßstab oft viel kleiner. |
| B07 | 0,95 | teilweise | 0,92 | dagegen | 22,8 Gt stehen in einem Szenario von 2021, das aber Ernährung und Heizen auf Erneuerbare mitzählt; Rebound ist dokumentiert. |
| B08 | 0,92 | dagegen | 0,92 | dagegen | Selbst 100 % Ersatz spart laut Modell 1,0 bis 1,7 Gt im Jahr 2050; Landnutzung und Biodiversität sind belegte Konflikte. |
| B09 | 0,85 | teilweise | 0,82 | kein beleg | 30 % weniger Materialabfall in einer Betriebsfallstudie, keine Übersicht und kein globaler Wert. |
| B10 | 0,93 | dagegen | 0,90 | kein beleg | 2 Gt vermiedenes Methan sind mehr, als Siedlungsabfall 2015 insgesamt verursachte (rund 0,84 Gt CO2eq). |
| B11 | 0,95 | teilweise | 0,90 | dagegen | 1,8 Gt liegen in der Größenordnung der IPCC-Option Brennstoffwechsel, decken aber nur einen Bruchteil der Industrie; Strom, Schrott und Biomasse sind knapp. |
| B12 | 0,85 | teilweise | 0,80 | dagegen | 2,5 Gt liegen am oberen Rand; Fläche, Wasser und Biodiversität sind mit hoher Sicherheit dokumentierte Konflikte. |
| B13 | 0,88 | teilweise | 0,95 | dagegen | 0,13 bis 0,53 Gt für 3D-Druck sind publiziert, stammen aber überwiegend aus der Nutzungsphase; bei Massenfertigung kann 3D-Druck schlechter sein. |
| C11 | 0,95 | teilweise | 0,92 | dagegen | Richtung und Anteil gestützt, aber 15 Gt übersteigen die heutigen Stromsektor-Emissionen (13,8 Gt). |
| C12 | 0,88 | dagegen | 0,90 | teilweise | Ziel 3 TWh liegt unter dem Bestand von 2017 (4,67 TWh). |
| C13 | 0,90 | teilweise | 0,90 | teilweise | 12 % CO2-Einsparung nur als alte US-Projektion bei Vollausbau; 1,8 Gt sind mehr als die Emissionen aller Netzverluste (rund 1 Gt). |
| C14 | 0,90 | teilweise | 0,86 | teilweise | 490 Mio. Menschen bis 2030 belegt, nicht 1 Mrd.; Bleibatterie-Abfall ist ein belegter Konflikt. |
| D15 | 0,93 | teilweise | 0,91 | teilweise | 4 Gt liegen in der Spanne des technischen Bodenpotenzials, aber weit über realistischen Ackerland-Schätzungen (1,0 bis 1,6 Gt) und nicht bei nur 50 % Umstellung. |
| D16 | 0,92 | teilweise | 0,86 | dagegen | 5 Gt sind mit Aufforstung und Biokohle als Potenzial belegt; Sättigung, Flächenkonkurrenz und Überschneidung mit D15 widersprechen „kaum Konflikte“. |
| D17 | 0,95 | dagegen | 0,91 | kein beleg | 2,8 Gt (co2_master) sind auf 50 Mio ha nicht erreichbar; nur die 0,185 Gt aus Band 4 haben die richtige Größenordnung. |
| D18 | 0,85 | dagegen | 0,92 | dagegen | Die 50 Mt zählen nur Transport; der Strombedarf vertikaler Farmen macht den Fußabdruck um ein Mehrfaches größer. |
| D19 | 0,85 | dagegen | 0,86 | dagegen | 0,27 Mt brutto sind für Industrieemissionen vernachlässigbar; viele Photobioreaktoren haben eine negative Energiebilanz. |
| E19 | 0,88 | dagegen | 0,83 | kein beleg | Große Studien finden kleine Effekte und keine Steigerung aufwendigen Handelns. |
| E20 | 0,85 | teilweise | 0,82 | teilweise | Beteiligung kann Umweltstandards heben; der Konflikt mit dem Tempo ist dokumentiert. |
| E21 | 0,85 | teilweise | 0,83 | teilweise | Wahrgenommene Fairness ist zentral für Akzeptanz; der „Gerechtigkeits-Index“ ist nicht definiert. |
| E22 | 0,83 | dagegen | 0,81 | teilweise | Gezielter Wertewandel gilt als unwahrscheinlich; dazu kommt Rebound. |
| F23 | 0,90 | teilweise | 0,88 | kein beleg | Begutachtung sagt Forschungserfolg begrenzt voraus; „+60 % Impact/€“ ist offen. |
| F24 | 0,87 | kein beleg | 0,87 | teilweise | Für 10→60 % Kommerzialisierung nichts gefunden; die Rolle von Patenten ist umstritten. |
| F25 | 0,92 | teilweise | 0,88 | teilweise | Offenheit fördert Folgeinnovation in manchen Feldern, in Chemie und Mechanik nicht nachweisbar. |
| F26 | 0,88 | teilweise | 0,87 | kein beleg | Frühe Förderung wirkt; eine Halbierung der Zeit bis zum Markt ist nicht belegt. |
| G27 | 0,93 | teilweise | 0,91 | kein beleg | Messung je Anlage ist möglich, der heutige Stand hat aber große Fehler. |
| H30 | 0,95 | teilweise | 0,90 | dagegen | Instrumente wirken, aber weit unter der Zielgröße; Verteilungskonflikte sind gut dokumentiert. |
| H31 | 0,90 | teilweise | 0,88 | teilweise | Klimagesetze senken Emissionen, aber nur wenige Maßnahmen wirken stark. |
| H32 | 0,90 | dagegen | 0,88 | teilweise | Internationale Verträge verfehlen meist ihre Wirkung, außer bei Handel, Finanzen und mit Durchsetzung. |
| I33 | 0,95 | teilweise | 0,90 | teilweise | Rund 1 Gt/Jahr liegt über dem Literaturmittel von 0,4 bis 0,7 Gt/Jahr; das Tempolimit wird mit Verbrennerflotte gerechnet, der Hebel setzt aber BEV voraus |
| I34 | 0,88 | kein beleg | 1,00 | dagegen | Die −0,3 Gt widersprechen der eigenen Herleitung (10 % von 1,0 = 0,1); starker Leichtbau bei Transportern kostet mehr, als er an Kraftstoff spart |
| I35 | 0,90 | teilweise | 0,90 | kein beleg | Sicherheitswirkung belegt (36 bis 59 % weniger Unfälle in der besten Variante), CO₂-Wirkung klein und uneinheitlich |
| I36 | 0,92 | dagegen | 0,90 | kein beleg | Kosteneffizienter Leichtbau senkt die CO₂-Emissionen der EU-Flotte bis 2050 nur um knapp 3,7 % |
| J01 | 0,90 | dagegen | 1,00 | dagegen | −3,0 Gt/Jahr übersteigen die gesamten grauen Emissionen aus Zement, Stahl und Aluminium (rund 2,1 Gt/Jahr); Flächenkonflikte sind dokumentiert |
| K01 | 0,95 | dagegen | 0,95 | teilweise | Kartiert wiederherstellbar sind 0,6 bis 0,8 Mio ha, Band 4 rechnet mit 7 bis 10 Mio ha. |
| K02 | 0,92 | dagegen | 0,95 | teilweise | Die Bindungsraten sind umstritten (laut einer Quelle mindestens zehnfach überschätzt), 10 Mio ha Fläche sind nicht belegt. |
| K03 | 0,90 | dagegen | 0,90 | teilweise | Geschätzter Gesamtverlust rund 3 Mio ha; Band 4 will 5 bis 8 Mio ha als „50 % der Verluste“ wiederherstellen. |
| K04 | 0,90 | teilweise | 0,95 | teilweise | 0,08 Gt sind aus Griscom hergeleitet, neuere Verlustdaten stützen den Schutzanteil aber nur zu weniger als der Hälfte. |

## Community-Einträge

Alle fünf führen S = E = C = 1,0. Das ist bei keinem haltbar.

| Eintrag | S 1,0 | E 1,0 | C 1,0 | Plausibilität | Kern |
|---|---|---|---|---|---|
| C-2026-001 PV + UV-C | TEILWEISE | KEIN BELEG | KEIN BELEG | 1,0: DAGEGEN | Feldversuch: weniger E. coli, kein messbarer Rückgang von Durchfall; LED mit 254 nm ist technisch falsch zugeordnet |
| C-2026-003 Zisternen + Silos | DAGEGEN | DAGEGEN | DAGEGEN | 0,75: DAGEGEN | 54 Mio. m³ sind 1,4 % der Haushaltsabgabe, nicht 40 %; 12 kWh/m³ ist rund Faktor 30 zu hoch |
| C-2026-004 wie 003, mit Schwimmern | DAGEGEN | DAGEGEN | DAGEGEN | 0,75: DAGEGEN | Gleiche Fehler, dazu 64 % Ersatzquote gegen 32,5 bis 38 % laut UBA |
| C-2026-007 Energieeffizienz | TEILWEISE | TEILWEISE | DAGEGEN | 0,75: KEIN BELEG | Großer Beitrag belegt; Rebound kann über die Hälfte der Einsparung aufzehren |
| C-2026-008 Präzisionsfermentation + Hanf | DAGEGEN | KEIN BELEG | DAGEGEN | 1,0: DAGEGEN | −2,0 Gt aus Milchprotein übersteigen die Gesamtemissionen des Milchsektors (1,71 Gt) |

Klare Rechen- und Sachfehler, unabhängig von der Bewertung:

- **C-2026-003 und -004:** 54 Mio. m³ sind 1,4 % der Wasserabgabe an Haushalte und Kleingewerbe, nicht 40 %. Trinkwasser braucht rund 0,4 kWh/m³ (Schweizer Wert), nicht 12. Beide Einträge beschreiben dieselben 54 Mio. m³.
- **C-2026-001:** 254 nm ist die Wellenlänge von Quecksilberlampen, nicht von LEDs. Ein Feldversuch fand keinen messbaren Rückgang von Durchfall, behauptet sind 60 % weniger Krankheiten.
- **C-2026-008:** Die angesetzten −2,0 Gt aus Milchprotein liegen über den Emissionen des gesamten Milchsektors (rund 1,7 Gt im Jahr 2015).

## Nebenbefund: CO₂-Werte

Dabei sind CO₂-Werte aufgefallen, die in der Gesamtsumme (−56,20 Gt) stecken. Sie gehören nicht zu S und C, sind für einen Peer-Review aber wichtiger. Nichts davon ist geändert.

| Wert | Geführt | Befund |
|---|---:|---|
| **D17 Hanf** | −2,8 Gt | Band 4 leitet nur −0,185 Gt her (50 Mio ha × 3,7 t). Der geführte Wert entspräche 56 t CO₂ je Hektar; Deng et al. 2026 nennen netto rund 2,5 t. Mit dem Band-4-Wert läge die Summe bei rund −53,6 Gt |
| **K01 Mangroven** | −0,60 Gt | Gerechnet mit 8,5 Mio ha Wiederherstellung. Kartierte Schätzungen nennen 0,6 bis 0,8 Mio ha, zählen aber ältere Verluste nur teilweise mit |
| **C-2026-008** | −3,0 Gt | siehe oben |
| **J01 Gebäude** | −3,0 Gt | Graue Emissionen aus Zement, Stahl und Aluminium zusammen rund 2,1 Gt. Betriebsenergie ist bei J01 ausgeschlossen |
| **C11 Erneuerbare** | −15 Gt | Der Stromsektor verursachte 2024 weltweit 13,8 Gt. Möglich nur gegen einen wachsenden Trend oder mit Elektrifizierung, beides ist nicht genannt. In der Summe zählt die Domäne C mit −12,3 Gt |
| **I34 Transporter** | −0,3 Gt | Die eigene Herleitung (10 % von 1,0 Gt) ergibt 0,1 |
| **Domänen A, E, F, G, H** | zusammen −13,2 Gt | Diese Hebel wirken überwiegend indirekt, indem sie andere Hebel beschleunigen. Deren Wirkung ist schon gezählt. Das sind 23 % der Summe; ein Abzug zwischen den Domänen fehlt (siehe auch LIMITATIONS 16) |

## Optionen, gewählt wurde A

| Option | Was passiert | Folge für SEC-J (heute 5 Hebel) |
|---|---|---|
| **A (Empfehlung)** | Gleiche Methode wie bei E: fünf Ankerstufen, Wert nur mit Beleg, sonst `?`. Alle Hebel werden anhand der gefundenen Quellen neu bewertet. Zusätzlich gilt: S nennt ein Ziel mit Quelle, C nennt die bekannten Zielkonflikte mit Quelle | höchstens 5 Hebel, Werte eher niedriger. Wie viele, zeigt erst die Neubewertung |
| **B** | Werte bleiben, werden aber überall als „Autoren-Urteil, nicht belegt“ gekennzeichnet | 5 Hebel, unverändert, aber angreifbar |
| **C** | S und C ohne vollen Beleg sofort auf `?`, ohne Neubewertung | kein Hebel |

**Warum A:** S, E und C folgen dann derselben Regel. Für 37 S-Werte und 28 C-Werte gibt es Quellen, aus denen sich ein neuer Wert prüfen lässt. Bei B müsste die Arbeit erklären, warum E einen Beleg braucht und S und C nicht.

**Community-Einträge, umgesetzt:** S, E, C und Plausibilität stehen auf `?`, die Sachfehler in `canon/de/04_Band4_Community_Integrations.md` sind berichtigt. Dabei auch berichtigt: D16 in Band 4 („2500 Gt C verloren“ → rund 133 Gt C, Sanderman et al. 2017). Die −3,0 Gt von C-2026-008 werden zusammen mit den CO₂-Werten geprüft.

**CO₂-Nebenbefund:** eigener Auftrag, Vorschlag in `DEC_2026-12-20_d17_enabler_co2_vorschlag.md`, zuerst D17 und die Domänen A, E, F, G und H, weil sie die Gesamtsumme am stärksten bewegen.

## Grenzen

- Schnellrecherche durch KI-Agenten, meist Abstracts. Was je Quelle gelesen wurde, steht in den Einzeldateien.
- Alle 102 DOIs sind auf Existenz, Titel und Jahr geprüft. Am Abstract oder Original zusätzlich gegengelesen sind die Kernaussagen zu K01, K03, D17, C12, E19, H32 und C-2026-001.
- Gesperrt oder nur teilweise lesbar waren unter anderem mehrere IPCC-Kapitel. Pauliuk 2021 und IEA 2023 vor einer Übernahme in den Kanon am Original prüfen. Für die Umsetzung zusätzlich gegengelesen: Mishra 2022 (Abstract, J01 C) und Fletcher 2024 (Original, 4,4 kg Saccharose je kg Protein).
- State of CDR 2024 (Teil des Belegs zu D16 C) lag nur als Suchauszug vor; der Wert stützt sich auf Fuss et al. 2018.
- J ist nicht geprüft. Die Fallbeispiele in Band 4 sind es ebenfalls nicht.
