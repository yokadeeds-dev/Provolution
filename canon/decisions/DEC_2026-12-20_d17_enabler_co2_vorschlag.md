# DEC 2026-12-20: CO₂-Wert D17 Hanf und die indirekten Domänen A, E bis H

**Datum:** 2026-12-20
**Status:** ENTSCHIEDEN, Option A (Yoka, Entscheidungskarte „Hanf berichtigen, A/E–H nicht addieren“, 2026-12-20). Für Hanf gilt der zweite Entscheid vom selben Tag: „−0,12 Gt, vorläufig“, weil der Volltext der Quelle nicht lesbar war (Abschnitt 0). Beides ist umgesetzt und gilt mit dem Merge durch Yoka.
**Auftrag:** Yoka, Entscheidungskarte „Ja, alle drei (1A 2A 3A)“, 2026-12-20
**Betrifft:** `canon/data/co2_master.yaml` v1.11, `impact_master.yaml` v2.18, `canon/STATUS.md`, Monte-Carlo-Skripte

## 0. Umsetzung

| Kennzahl (Gt pro Jahr) | vorher | **jetzt** |
|---|---:|---:|
| direkte Summe, brutto | −56,20 | **−40,32** |
| Anteil an 57,7 Gt | 97,4 % | **69,9 %** |
| mit weichen Vermeidungen (−28,5) | −84,70 | **−68,82** |
| realistisch netto, Szenario B | −41,6 [−51,0 bis −33,4] | **−31,6 [−38,8 bis −25,1]** |
| Stresstest, halbe Umsetzung | −14,0 | **−8,5** |
| alle Treibhausgase, brutto | −68,05 | **−52,17** |
| alle Treibhausgase, netto B | −50,7 [−60,2 bis −42,2] | **−40,6 [−48,1 bis −33,9]** |

- **A, E, F, G, H:** Werte unverändert ausgewiesen. Neues Feld `zaehlt_in_summe: false` in `co2_master.yaml`, dazu `gesamt.indirekt_nicht_addiert: -13.2`. Das Prüfskript rechnet beides nach.
- **Folge für die Szenarien:** Beim CO₂ erreicht im Median kein Szenario mehr die Netto-Null (C: 81,2 %, vorher 102,7 %). Auch über alle Treibhausgase fehlt knapp etwas (C: 98,9 %).
- **Korrekturnotiz:** `canon/en/CORRIGENDUM_2026-12-20_INDIRECT_DOMAINS.md`.

**D17 Hanf: −0,12 Gt, vorläufig, nur aus der Zusammenfassung belegt** ([Deng et al. 2026](https://doi.org/10.1016/j.indcrop.2026.124623)). Rechnung: 50 Mio. ha × 2,46 t CO₂/ha = 0,123 Gt.

- **Volltext nicht gelesen:** Der Verlag sperrt den automatischen Abruf, eine freie Kopie wurde nicht gefunden.
- **Ungeklärt:** Von brutto 9 bis 24,75 t auf netto 2,46 t müssten 6,5 bis 22 t Anbau-Emissionen je Hektar abgehen. Das ist auffällig viel. Die Zusammenfassung erklärt es nicht.
- **Warum trotzdem ersetzt:** −2,8 Gt entsprächen 56 t je Hektar, mehr als der höchste Bruttowert in Band 4 (45 t).
- **Nächster Schritt:** Volltext lesen, dann den Wert bestätigen oder ändern.

**Nachtrag 2026-12-21, Volltext geprüft:** Das PDF kam von Yoka; Auszug und Prüfung stehen in `canon/belege/auszuege/deng2026.txt` und `canon/data/belege.yaml`.

- **Wert bestätigt:** 2,46 t CO₂/ha je Saison steht auf S. 7 als einziger verfügbarer Netto-Wert. D17 bleibt bei −0,12 Gt.
- **Lücke zwischen Brutto und Netto erklärt:** Der Netto-Wert stammt aus einer Einzelstudie ([Pervaiz und Sain 2003](https://doi.org/10.1016/S0921-3449(02)00173-8), 0,67 t C/ha × 3,67). Er ist nicht aus den Bruttowerten abzüglich Anbau gerechnet.
- **Bleibt vorläufig:** Es gibt nur diese eine Studie, und sie ist im Original nicht gelesen.

Die folgenden Abschnitte sind der Vorschlag, wie er zur Entscheidung vorlag.

## Kurz

Zwei Posten in der Summe von −56,20 Gt sind nicht hergeleitet:

| Posten | in der Summe | Befund |
|---|---:|---|
| D17 Hanf | −2,8 Gt | rund 20-mal so viel, wie die Fläche aus Band 4 hergibt |
| Domänen A, E, F, G, H | −13,2 Gt | indirekte Wirkung über andere Hebel, die schon mit eigenen Werten gezählt sind |

## 1. D17 Hanf

| Rechnung | Ergebnis |
|---|---:|
| geführter Wert −2,8 Gt auf 50 Mio. ha (Band 4) | 56 t CO₂ je Hektar und Jahr |
| höchster Bruttowert in Band 4 (drei Ernten, nur warme Subtropen und Tropen) | 45 t/ha |
| Bruttofaktor in `co2_master.yaml` (Carus et al. 2013) | 15 t/ha |
| Band 4, Wirkung: 50 Mio. ha × 3,7 t | **−0,185 Gt** |
| Übersichtsarbeit, netto nach Anbau: 50 Mio. ha × 2,46 t | **−0,12 Gt** |

- **Herkunft der −2,8 Gt:** keine Herleitung im Repo. Der Wert steht seit dem ersten Commit (`ae65cf6`) dort.
- **Quelle:** [Deng et al. 2026](https://doi.org/10.1016/j.indcrop.2026.124623) (nur Abstract gelesen): brutto 9 bis 24,75 t, netto rund 2,46 t CO₂ je Hektar und Saison. Das Potenzial werde in der Literatur stark überschätzt.
- **Die 3,7 t aus Band 4** haben ebenfalls keine Quelle, liegen aber in derselben Größenordnung.
- **Weitere Überschneidung:** Dauerhaft gespeichert ist der Kohlenstoff nur in langlebigen Produkten. Diese sind bei B08 (−1,5), J01 (−3,0) und C-2026-008 (Hanf-Anteil −1,0) schon gezählt.
- **Was das nicht heißt:** Hanf wird wegen der Kaskaden empfohlen (Boden, Fruchtfolge, Biodiversität, Wertschöpfung). Daran ändert der CO₂-Wert nichts.

## 2. Domänen A, E, F, G, H

| Domäne | Wert | Wirkung laut `co2_master.yaml` und CO₂-Bilanz |
|---|---:|---|
| A Governance (A01 bis A06) | −8,2 | bessere Verteilung der Mittel, schnellere Umsetzung |
| E Bildung (E19 bis E21) | −1,8 | bessere Entscheidungen |
| F Innovation (F22, F23) | −2,1 | schnellere Verbreitung |
| G Monitoring (G27 bis G29) | −0,6 | Sichtbarkeit, Regeltreue |
| H Finanzierung (H30 bis H32) | −0,5 | Kapital, Regulierung |
| **Summe** | **−13,2** | **23,5 % der direkten Summe** |

Drei Gründe gegen das Addieren:

1. **Kein eigener Minderungsort.** Governance spart kein CO₂ selbst. Sie lässt Wind, Kreislauf oder Boden schneller wirken, und diese Tonnen stehen schon in B, C, D, I, J und K.
2. **Die Überschneidung ist nicht abgezogen.** `overlap_matrix.yaml` bereinigt nur innerhalb von B, C und D. `LIMITATIONS.md` Punkt 16 führt die Korrektur zwischen Domänen als teilweise offen.
3. **Die Wirkung steckt ein zweites Mal im Monte-Carlo.** Dort gibt es eine Umsetzungsrate (Szenario B: 75 %). Bessere Steuerung, Bildung und Geld sind genau das, was diese Rate hebt.

Für die 17 Einzelwerte fand sich keine Herleitung im Repo. Dass solche Hebel wirken, ist teilweise belegt, etwa CO₂-Preise mit 4 bis 15 % weniger Emissionen ([Döbbeling-Hildebrandt et al. 2024](https://doi.org/10.1038/s41467-024-48512-w)). Das ist aber die Minderung in Kraftwerken und Fabriken, keine zusätzliche.

**Gegenargument:** Ein Teil könnte zusätzlich sein, zum Beispiel sparsameres Verhalten, das kein anderer Hebel abdeckt. Wie groß er ist, sagt keine gelesene Quelle. Solange das offen ist, gehört er nicht in die Summe.

## 3. Folgen für die Headline-Werte

Gerechnet mit den unveränderten Skripten auf einer Kopie der Daten (10.000 Durchläufe, Seed 42). Alle Werte in Gt CO₂ bzw. CO₂eq pro Jahr.

| Kennzahl | heute | nur D17 (−0,12) | nur A, E bis H heraus | **beides** |
|---|---:|---:|---:|---:|
| direkte Summe, brutto | −56,20 | −53,52 | −43,00 | **−40,32** |
| Anteil an 57,7 Gt | 97,4 % | 92,8 % | 74,5 % | **69,9 %** |
| mit weichen Vermeidungen (−28,5) | −84,70 | −82,02 | −71,50 | **−68,82** |
| realistisch netto, Szenario B | −41,6 | −39,9 | −33,3 | **−31,6** |
| 90-%-Spanne dazu | −51,0 bis −33,4 | −48,9 bis −32,0 | −40,9 bis −26,5 | **−38,8 bis −25,1** |
| Stresstest, halbe Umsetzung | −14,0 | −13,1 | −9,4 | **−8,5** |
| alle Treibhausgase, brutto | −68,05 | −65,37 | −54,85 | **−52,17** |
| alle Treibhausgase, netto B | −50,7 | −49,0 | −42,3 | **−40,6** |

Mit −0,185 statt −0,12 Gt für D17 lägen die Summen um 0,065 Gt höher, netto ohne spürbaren Unterschied.

## 4. Optionen

| | Option | Folge |
|---|---|---|
| **A (Empfehlung)** | D17 auf −0,12 Gt. A, E bis H bleiben als Hebel mit ihren Werten sichtbar, aber als „Wirkung über andere Hebel, nicht addiert“ | Summe −40,32, netto −31,6. Jede Tonne wird einmal gezählt |
| **B** | nur D17 berichtigen, A und E bis H als offene Frage kennzeichnen | Summe −53,52, netto −39,9. Die größere Doppelzählung bleibt |
| **C** | nichts ändern, beide Punkte nur in LIMITATIONS vermerken | Headline bleibt, der Einwand kommt voraussichtlich im Peer-Review |

**Warum A:** Die Rechnung hält dann der naheliegendsten Gutachterfrage stand. Fast 100 % der Weltemissionen direkt zu mindern ist ohne die indirekten Posten nicht gedeckt; rund 70 % sind es nach heutigem Stand rechnerisch.

**Umsetzung bei A:** `co2_master.yaml`, `impact_master.yaml`, Monte-Carlo-Ergebnisse, STATUS, LIMITATIONS, Band 4 und Band 5, HEBEL_KATALOG, Manuskript v0.2, Carbon-Flow-Grafik, Prüfskript und ein neues Corrigendum.

## 5. Noch offen, unabhängig von dieser Wahl

Auch nach A ist die Summe nicht fertig geprüft. Noch ohne belastbare Herleitung:

- C-2026-008 Präzisionsfermentation und Hanf: −3,0 Gt, mehr als der ganze Milchsektor (rund 1,7 Gt)
- J01 Gebäude: −3,0 Gt (Schätzung)
- B07 Kreislaufwirtschaft: −23 Gt brutto, Quellen reichen von rund 1,4 bis 22,8 Gt
- I34: 0,1 oder 0,3 Gt
- die weichen Vermeidungen von −28,5 Gt

## Grenzen

- KI-gestützter Vorschlag, nicht extern geprüft.
- Deng et al. nur im Abstract gelesen; vor der Übernahme im Volltext prüfen. (Erledigt 2026-12-21, siehe Nachtrag in Abschnitt 0.)
- Die Monte-Carlo-Rechnung ändert nur die direkte Summe. Kaskaden und Folgewirkungen bleiben gleich, auch wenn ein Teil davon an Hanf hängt.
