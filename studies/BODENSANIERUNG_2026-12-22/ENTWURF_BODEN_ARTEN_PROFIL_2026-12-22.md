# Entwurf: Boden-und-Arten-Profil

**Stand:** 22.12.2026 · **Status:** angenommen am 22.12.2026 (`DEC_2026-12-22_boden_arten_profil`), Regeltext jetzt in der Spec §13

## 1. Vorschlag in Kürze

- **Ein Profil mit vier Feldern statt einer einzelnen Zahl.** Es zeigt, was eine Maßnahme bei Schadstoffen, Giftwirkung, Bodenleben und Arten bewirkt.
- **Jedes Feld braucht einen Beleg.** Ohne Beleg steht dort **?**.
- **Kein Verrechnen:** nicht mit CO2, nicht mit SEC-J, nicht zu einer Gesamtnote.
- **Der vorhandene Biodiversitätswert im Kanon sollte zurückgezogen werden.** Er hat keine Quelle und widerspricht dem Modell, auf dem diese Messgröße beruht.

## 2. Berichtigung

Ich hatte geschrieben, der Kanon habe keine Kennzahl für Biodiversität. **Das war falsch.** Es gibt eine, sie ist aber nicht belegt:

| Stelle | Angabe | Befund |
|---|---|---|
| `impact_master.yaml` | MSA 0,58 (2025) → 0,72 (2050), +24 % | ohne Quelle |
| Band-3- und Band-5-Bausteine, H01 | MSA 0,42 → 0,54 | keine Quelle an der Zahl |
| `PEER_REVIEW_PACKAGE.md` | übernimmt beide Werte | gleiche Lücke |

**MSA** (Mean Species Abundance) misst, wie viel von der ursprünglichen Häufigkeit der Arten übrig ist. 1 heißt unberührt, 0 heißt alles verloren.

**Vergleich mit der Literatur:** [Schipper 2020](https://doi.org/10.1111/gcb.14848) schätzt den weltweiten Wert für 2015 auf **0,56**. Bis 2050 sinkt er in allen drei gerechneten Szenarien, auch im günstigsten (−0,02). Ein Anstieg um 0,14 wäre also eine sehr starke Behauptung und bräuchte eine eigene Rechnung.

## 3. Warum keine Einzelzahl?

- **MSA erfasst Schadstoffe nicht.** Das Modell von Schipper kennt als Verschmutzung nur Stickstoff aus der Luft. Metalle und Pestizide fehlen. Für Bodensanierung ist es damit blind.
- **Globale Kennzahlen taugen nicht für einzelne Flächen.** Eine [Übersicht über 573 Kennzahlen](https://ecoevorxiv.org/repository/object/7210/download/13930/) (Preprint) empfiehlt dafür Messungen vor Ort. Sie nennt auch die Kritik an Sammelindizes: Gewichte sind subjektiv und Ursachen werden verdeckt.
- **Für das Bodenleben fehlen Grenzwerte.** Die EU lässt es künftig messen, legt aber noch keine Kriterien fest ([Agroecology Europe](https://www.agroecology-europe.org/wp-content/uploads/2025/12/Factsheet_Agroecology-for-the-SML.pdf), [EIGA](https://www.eiga.eu/uploads/documents/ENL035.pdf) zur [Richtlinie 2025/2360](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=OJ:L_202502360)). Auch Riggi 2025 ([Ecological Indicators](https://research.wur.nl/en/publications/establishing-assessment-criteria-for-soil-bioindicators-insights-/), nur Zusammenfassung gelesen) fand für die meisten Bodentiere zu wenig Daten.

## 4. Die vier Felder

Die ersten drei folgen der Norm [ISO 19204](https://www.iso.org/standard/63989.html) für belastete Böden: Chemie, Ökotoxikologie, Ökologie. Das vierte Feld ist meine Ergänzung.

| Feld | Frage | Messgröße |
|---|---|---|
| **1. Schadstoff** | Ist weniger Gift verfügbar? | Gehalt im Boden, pflanzenverfügbarer Anteil, Gehalt in der Ernte im Verhältnis zum Grenzwert |
| **2. Giftwirkung** | Schadet der Boden Lebewesen noch? | Labortest, zum Beispiel mit Regenwürmern oder Pflanzen |
| **3. Bodenleben** | Erholt sich das Leben im Boden? | Regenwürmer, Bakterien und Pilze (DNA), Bodenatmung |
| **4. Arten über dem Boden** | Kommen mehr Arten vor? | Artenzahl und Häufigkeit im Vergleich zu einer Kontrollfläche; MSA, wenn eine naturnahe Vergleichsfläche vorliegt |

Dazu kommt eine **Flächenangabe in Mio. Hektar**, aber nur mit Beleg.

### Bewertung je Feld

| Zeichen | Bedeutung |
|---|---|
| **+** | Verbesserung gegenüber einer Kontrolle gemessen |
| **0** | gemessen, kein klarer Unterschied |
| **−** | Verschlechterung gemessen |
| **±** | gemessen, Ergebnisse gemischt |
| **?** | nicht gemessen oder kein gelesener Beleg |

### Regeln
1. **Messung im Freien** mit Kontrolle oder Vorher-Vergleich. Topf und Gewächshaus zählen nur als Hinweis.
2. **Aufnahme in Pflanzen ist kein Beleg** für saubereren Boden.
3. **Ein Minus wird nie mit einem Plus verrechnet.** Es löst eine Auflage aus.
4. **Das Natur-Tor bleibt vorrangig.** Ein gutes Profil hebt kein Veto auf.

## 5. Probe an sechs Beispielen

| Maßnahme | Schadstoff | Giftwirkung | Bodenleben | Arten | Beleg |
|---|---|---|---|---|---|
| **Kalkung** | + | ? | ? | ? | [Qin 2026](https://doi.org/10.3390/biology15030207): verfügbares Cadmium −33 %, Korn −45 % |
| **Bodenwäsche** | + | ? | ± | ? | [Noller 2022](https://doi.org/10.3390/toxics10110652): Blei −76 %; Mikroben nicht gehemmt, Bodenstruktur schlechter |
| **Bodenmischung** | ± | ? | 0 | ? | [Huang 2021](https://doi.org/10.1371/journal.pone.0255137): meiste Metalle gesunken, Cadmium nicht; Vielfalt der Bakterien gleich |
| **Weide statt Acker** | ? | ? | ? | ± | [Rowe 2010](https://doi.org/10.1016/j.biombioe.2010.08.046) (nur Zusammenfassung gelesen): mehr Hautflügler, Fluginsekten insgesamt gleich |
| **Hanf auf belastetem Boden** | ? | ? | ? | ? | Pollen lockt Bienen an, ein Vergleich mit anderen Kulturen fehlt |
| **Agroforst (D14)** | ? | ? | ? | + | [Mupepele 2021](https://doi.org/10.1186/s12862-021-01911-9): Bäume auf Acker rund 1,6-mal so viele Arten, Effekt klein |

### Was die Probe zeigt
- **Das Profil trennt gut:** Kalkung schützt die Nahrung, sagt aber nichts über die Artenvielfalt.
- **Die Lücken werden sichtbar.** Das Feld „Giftwirkung“ ist überall leer. Danach habe ich allerdings nicht gezielt gesucht.
- **Schwachstelle:** Kalkung und Bodenmischung stützen sich je auf eine einzige Arbeit. In Qin 2026 sind auch Topfversuche enthalten, das Plus ist daher vorläufig.

## 6. Was das für die Hebel hieße

- **Pflicht** für Hebel mit Eingriff in Boden oder Fläche, zuerst **D14 bis D22 und B12**.
- **Freiwillig** für alle anderen.
- Die CO2-Summe und die 56 Hebel bleiben unverändert.

## 7. Empfehlung

1. **Profil einführen** und mit Boden, Moor, Wald und Agroforst beginnen.
2. **Die MSA-Werte zurückziehen** (0,58 → 0,72 und H01 0,42 → 0,54), bis eine Rechnung vorliegt.
3. **Später prüfen:** Auch die Angaben zu Pestiziden, Lebensräumen und Wasser im selben Block von `impact_master.yaml` stehen dort ohne Quelle.

## 8. Grenzen

- Die Auswahl der Felder und die fünf Zeichen sind **Setzungen**, keine Messwerte.
- Die EU-Richtlinie konnte ich nicht bis zum Anhang lesen. Die Angaben dazu stammen aus zwei Verbandsübersichten.
- Von der Norm ISO 19204 kenne ich nur die öffentliche Kurzbeschreibung.
- Die Volltexte lagen mir als automatische Zusammenfassung vor.
