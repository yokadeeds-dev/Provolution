# DEC 2026-12-19: Methode für den E-Wert

**Status:** Methode ENTSCHIEDEN (Yoka, 2026-12-19, Entscheidungskarte: „Experten-Urteil, Skala, Beleg“). Die Neubewertung unten ist der Vorschlag dazu und im Kanon umgesetzt (impact_master v2.15); sie gilt mit dem Merge durch Yoka.

## Regel

E ist ein Experten-Urteil auf der festen Skala aus `studies/SECJ_INDEPENDENT_TEST_2026-10-14/RUBRIC.md`, für alle Domänen gleich. Verglichen wird mit realistischen Alternativen für dasselbe Ziel: 0,00 deutlich teurer als jede vernünftige Alternative · 0,25 teurer als die meisten · 0,50 durchschnittlich · 0,75 günstiger als die meisten · 1,00 unter den günstigsten bekannten Wegen.

Ein Wert wird nur vergeben, wenn alle vier Punkte erfüllt sind:
1. Die Quelle vergleicht Kosten oder Aufwand, oder erlaubt den Vergleich, mit mindestens einer realistischen Alternative für dasselbe Ziel.
2. Sie deckt den Hauptteil des Hebels ab, wie Band 4 ihn definiert.
3. Die Zahl wurde in der Quelle selbst gelesen.
4. Es gibt keine gleich starke Gegenquelle.

Sonst `?`. Das heißt „nicht belegt“, nicht „ineffizient“. Vergeben werden nur die fünf Ankerwerte, um keine Scheingenauigkeit zu erzeugen. Die Werte sind ein KI-gestützter Vorschlag für das Urteil des Autors und gelten als Selbstbewertung, bis unabhängige Rater sie geprüft haben. Alte Werte waren kein Ausgangspunkt.

## Neubewertung: Hebel mit Beleg

| Hebel | E alt | E neu | SEC-J alt | SEC-J neu | Vergleich und Quelle |
|---|---:|---:|---:|---:|---|
| C11 | 0,95 | 0,75 | 0,93 | 0,88 | Wind an Land 0,034 und Solar 0,043 USD/kWh, 53 % bzw. 41 % unter fossil (IRENA 2025, Kosten 2024). Integrationskosten nicht enthalten, deshalb nicht 1,00 |
| D16 | 0,92 | 0,75 | 0,90 | 0,85 | USD/t CO₂: Aufforstung 5 bis 50, Boden 0 bis 100, Biokohle 30 bis 120 gegen BECCS 100 bis 200 und DACCS 100 bis 300 (Fuss et al. 2018, doi 10.1088/1748-9326/aabf9f). Sättigung und Umkehrbarkeit der Senken bleiben |
| K01 | 0,90 | 0,50 | 0,93 | 0,83 | Schutz 12, Wiederherstellung 270 USD/t (Blue Carbon Cost Tool 2025) gegen die Alternativen aus Fuss et al. |
| K02 | 0,88 | 0,00 | 0,92 | 0,70 | Schutz 2.370, Wiederherstellung 2.430 USD/t (ebd.), weit über DACCS |
| K04 | 0,85 | 0,00 | 0,90 | 0,69 | Schutz 400, Wiederherstellung 1.300 USD/t (ebd.), über der DACCS-Schätzung von 100 bis 300, der Schutz aber innerhalb der Literaturspanne bis 1.000 |

Bei K01, K02 und K04 zählt nur das Ziel CO₂. Küstenschutz und Fischerei sind in USD/t nicht enthalten.

## Neubewertung: `?`

| Hebel | Grund |
|---|---|
| A01 bis A06, B09, E19, E22, F26, I34, K03 | kein Beleg gefunden |
| B07, B10, C12, C13, D15, D17, I33, I36, J01 | Quelle deckt nur einen Teil ab oder vergleicht nicht mit Alternativen |
| B08, B11, B12, B13, D18, D19 | Belege nicht hebelspezifisch oder nur für Teilpfade (B11: Hanf-Reduktionsmittel ohne Kostendaten) |
| C14 | Kostenvergleich nur für ein Land (Nigeria) |
| H30 | belegt ist nur die CO₂-Bepreisung, der Hebel ist ein Finanzierungsportfolio. Revidiert die frühere Einstufung „belegt“ |
| I35 | Nutzen-Kosten-Werte gelten für andere ISA-Varianten und die Verkehrssicherheit, nicht für CO₂ |
| E20, E21, F23, F24, F25, G27, H31, H32 | unverändert `?` (`DEC_2026-12-18_roi_belege_e_werte.md`) |

## Folge

Nach der Regel vom 2026-12-18 entfällt ein Durchschnitt, sobald einem Hebel E fehlt. Damit werden alle Domain-Ø SEC-J (A 0,92 · B 0,884 · C 0,90 · D 0,894 · I 0,913 · J 0,93 · K 0,913) und der Gesamt-Ø (0,90) nicht berechenbar. S, C, J, J-Veto, Warnschwellen und CO₂-Werte bleiben unverändert.

K02 und K04 lösen mit E = 0,00 den Flag INEFFIZIENT aus (E < 0,40, Pflicht-Hinweis ohne Veto, Extension v2.0 §3). Ihr SEC-J liegt jetzt unter 0,80 und damit in der Stufe „bedingt tragfähig“.

## Abgleich mit der Flächenrechnung D19/K03 (`DEC_2026-12-19_d19_k03_flaechenrechnung`)

Beide Hebel haben E = `?`, es gibt keinen Widerspruch. Die kleineren CO₂-Mengen erhöhen die Kosten je Tonne stark: Bei D19 stehen 25 Mrd € Investition rund 0,27 Mt CO₂/Jahr gegenüber. Das ist kein Beleg für einen niedrigen E-Wert, weil Investition und Ertrag Annahmen aus Band 4 ohne Quelle sind und der Hebel auch Eiweiß liefern soll. Wird E später belegt, ist mit den neuen Mengen zu rechnen.

## Umgesetzt

`impact_master.yaml` v2.15 · `co2_master.yaml` (Ø) · Band 1, 2, 3, 4, 5 (DE und EN) · Extension v2.0 · SECJ_SPEC · RUNBOOK · STATUS · LIMITATIONS 19 · HEBEL_KATALOG v1.19 · Executive Summary EN · Manuskript v0.2 · Audit-Checks 4, 9 und 13 · Tabellengenerator. Frühere Werte stehen je Hebel unter `e_bis_v2_14`.

## Offen

- Unabhängiger Test: `author_scores.csv` bleibt auf Stand v2.14. Vor der Vorab-Registrierung ist zu klären, wie F2 mit fehlenden E-Werten umgeht (Hinweis in PROTOCOL.md).
- Die Gewichts-Sensitivität beschreibt den Stand v2.14.
- AUTO-INTEGRATE arbeitet mit den Schwellen SEC ≥ 0,82 und E ≥ 0,70. Ohne E ist dort keine Aufnahme begründbar.
- Community-Einträge tragen E aus eigener Zählung und sind nicht geprüft. F22, G28 und G29 hatten nie einen E-Wert.
- S und C sind nicht auf Belege geprüft. Nachtrag 2026-12-20: geprüft und nach derselben Regel neu bewertet, siehe `DEC_2026-12-20_s_c_belege_pruefung.md`. Seitdem hat nur noch C11 einen SEC-J (0,69).
- Das eingefrorene Manuskript v0.1 nennt weiter Durchschnittswerte. Nachtrag 2026-12-20: Korrekturnotiz angelegt, `canon/en/CORRIGENDUM_2026-12-20_E_SCORES.md`.

---

# Anhang: Entwurf, der zur Entscheidung vorlag

# DEC 2026-12-19: Nach welcher Methode wird E vergeben?

**Status:** ENTWURF, **nicht entschieden**. Kein Score ist geändert.
**Auftrag:** Yoka, 2026-12-19: „Erst E-Methode klären“
**Gehört zu:** `DEC_2026-12-19_e_werte_pruefung.md` (33 von 35 geprüften E-Werten ohne tragenden Beleg)

## Kernbefund

1. **Der Kanon enthält mindestens sechs verschiedene E-Definitionen.** Keine davon ist die, nach der die Scores entstanden sind.
2. **Die E-Werte in den Scores sind gesetzt, nicht berechnet.** Sie stehen seit der ältesten Fassung im Altrepo (2026-01-22) in Band 4. Die Kostenformel E-II ist erst seit 2026-04-18 nachweisbar.
3. **Die Formel E-II taugt in ihrer jetzigen Form nicht als Ersatz.** Sie setzt jeden Hebel, der so teuer ist wie der Median oder teurer, auf 0,00. Das trifft immer mindestens die Hälfte der Hebel, egal wie gut sie sind.

## 1. Wo E definiert ist

| Fundstelle | Wörtlich | Art |
|---|---|---|
| Band 1, 2.2 | „Jede Maßnahme minimiert Ressourcenverbrauch bei gegebener Wirkung“; `min(R(M))` unter `W(M) ≥ W_min` | Auswahlregel, keine Skala |
| Entscheidungskarte, Z. 189 | `1 - R(M)/R_max` | Budget-Anteil |
| Band 3, Kap. 5.0 (Z. 515) | `E(M) = W(M) / R(M)` | Wirkung je Euro, nicht auf 0–1 begrenzt |
| Band 3, 5.9 (Z. 781) | `E(M) = Σ wᵢ × (Wᵢ / Rᵢ) / Benchmark_i` | mehrere Ressourcen, bester Wert als Maßstab |
| Band 3, Anhang B.3 (Z. 2534) | `E(M) = NPV(M) / max(NPV)` | Kapitalwert gegen den besten |
| Band 3, Anhang B.3 (Z. 2566) | `E(M) = E_CO2(M) / max(E_CO2)` | CO₂ je Euro gegen den besten |
| Band 5, 2.1 (E-I) | `1 − R(M) / R_max(M)`, „Gültig für: A-, H-Domäne“ | Budget-Anteil |
| Band 5, 2.1 (E-II) | `max( 0, min( 1, 1 − cost_rate(M) / cost_rate_benchmark ) )`, „Gültig für: B-, C-, D-, I-, J-Domäne“ | Kosten je Tonne gegen den Median |
| `SECJ_SPEC_v1.0.md`, Z. 41 und 54 | „wirkungsstark“; „CO₂-Wirkungspfad pro €/kWh“ | Beschreibung, keine Formel |
| `06_framework_extensions_v2.0_SECJ.md`, Z. 45 | „Efficient — ressourcen-effizient?“ | Leitfrage, keine Formel |
| `impact_master.yaml`, `portfolio_benchmark` | wie E-II, mit Ergebnissen für 11 Hebel | nicht in die Scores übernommen |
| Manuskript v0.1, Z. 166 (eingefroren) | `E(M) = 1 − R(M) / R_max` „inverse resource fraction“ | Budget-Anteil |
| Manuskript v0.2, Z. 167 | wie v0.1, dazu „for impact measures normalized against the portfolio median cost rate“ | E-I und E-II |
| Manuskript v0.2, Limitations 5 | „The scores are graded expert judgements by the author, derived partly from legacy values“ | Experten-Urteil |
| `RUBRIC.md`, Achse E | Aufwand zur Wirkung, „verglichen mit realistischen Alternativen“, fünf Ankerpunkte | Bewertungsskala |

**Manuskript v0.2 enthält beides:** die Formel im Methodenteil und das Experten-Urteil in den Limitations. Für E, F, G und K legt Band 5 gar keine Formel fest.

**Nicht geprüft:** Paper-A-Entwürfe. Im Repo liegen keine, und die Projekt-Bibliothek war für diese Prüfung nicht erreichbar.

## 2. Die Kostenformel E-II

`cost_rate = R / W` mit Kosten R über 10 Jahre (Anschaffung plus 10 × laufend) und Wirkung W in Gt CO₂ über 10 Jahre. Maßstab ist der Median der 11 Hebel: **26,0 €/t** (Stand 2026Q1, gestellt von D16).

| Hebel | Kosten R (€) | W (Gt) | €/t | E nach Formel | E im Score | SEC-J heute | SEC-J mit Formel |
|---|---:|---:|---:|---:|---:|---:|---:|
| B09 | 0,7 Mio | 0,2 | 0,0035 | 1,00 | 0,95 | 0,85 | 0,86 |
| B07 | 1,5 Mrd | 230 | 0,0065 | 1,00 | 0,92 | 0,93 | 0,95 |
| B08 | 15 Mrd | 15 | 1,00 | 0,96 | 0,87 | 0,90 | 0,92 |
| B10 | 30 Mrd | 20 | 1,50 | 0,94 | 0,90 | 0,91 | 0,92 |
| D15 | 700 Mrd | 40 | 17,5 | 0,33 | 0,92 | 0,92 | 0,77 |
| D16 | 1,3 Bio | 50 | 26,0 | 0,00 | 0,92 | 0,90 | 0,67 |
| C11 | 4,0 Bio | 150 | 26,67 | 0,00 | 0,95 | 0,93 | 0,69 |
| D17 | 150 Mrd | 1,85 | 81,1 | 0,00 | 0,93 | 0,93 | 0,70 |
| C13 | 600 Mrd | 5 | 120 | 0,00 | 0,93 | 0,90 | 0,67 |
| C14 | 900 Mrd | 3 | 300 | 0,00 | 0,88 | 0,89 | 0,67 |
| D18 | 300 Mrd | 0,5 | 600 | 0,00 | 0,82 | 0,88 | 0,67 |

**Warum C11 auf 0,00 fällt:** C11 kostet 26,67 €/t, der Median liegt bei 26,0 €/t. C11 ist also 2,6 % teurer als der mittlere Hebel und bekommt deshalb den niedrigsten möglichen Wert. Dabei ist gerade bei C11 durch Quellen belegt, dass Wind und Solar günstiger sind als die fossile Alternative. Die Formel stellt eine andere Frage: nicht „günstiger als die Alternative?“, sondern „günstiger als die anderen Provolution-Hebel?“.

**Schwächen der Formel:**
- Null ab dem Median. Ein Hebel mit 26,67 €/t und einer mit 600 €/t bekommen denselben Wert.
- Der Wert eines Hebels ändert sich, sobald andere Hebel dazukommen oder wegfallen.
- Gerechnet werden nur Ausgaben. Einsparungen und Erträge fehlen, obwohl Band 4 für alle 11 Hebel einen Break-Even nennt.
- 14 der 25 einzeln bewerteten Hebel fehlen: B11 bis B13, C12, D19, I33 bis I36, J01 und K01 bis K04.

**Eingangswerte ohne Beleg:** Die Kosten stammen aus dem Abschnitt „Ressourcen“ in Band 4 und haben dort keine Quelle. B07 rechnet mit €1,5 Mrd für 230 Gt. Bei vier Hebeln weicht die Wirkung W von `co2_master.yaml` ab:

| Hebel | W im Benchmark (Gt in 10 Jahren) | W nach `co2_master.yaml` |
|---|---:|---:|
| B09 | 0,2 | 5 |
| C13 | 5 | 18 |
| C14 | 3 | 12 |
| D17 | 1,85 | 28 |

Mit den Werten aus `co2_master.yaml` sinkt der Median auf 17,5 €/t. D17 springt von 0,00 auf 0,69, D15 fällt von 0,33 auf 0,00. Das Ergebnis hängt also stark an unbelegten Eingaben.

**Zwei Maßstäbe:** Das Rechenbeispiel in Band 5 nutzt einen Median von €67,8 Mio/Gt, also rund 0,07 €/t. Der Benchmark in der YAML liegt bei 26 €/t. Das ist etwa das 380-Fache.

## 3. Wie E tatsächlich vergeben wurde

| Datum | Vorgang |
|---|---|
| 2026-01-22 | Älteste Fassung im Altrepo: Band 4 (v4.1 und v4.2) enthält E-Werte für 30 Hebel, ohne Herleitung |
| 2026-01-22 | Band 5 rechnet für B07 mit der Budget-Formel: `E(B07) = 1 - 156/200 = 0.22`. Nächste Zeile: „Korrektur für Wirkung: E = 0.90 (hocheffizient)“ |
| 2026-04-18 | Kostenformel E-II mit Benchmark erstmals nachweisbar. Die Scores bleiben unverändert |
| 2026-05-28 | Nachrüstung auf SEC-J: „Für jeden Hebel wurden die SEC-Legacy-Werte importiert“. Neu vergeben wurde nur J |
| 2026-05-29 | Rest-Hebel (I, J, K, B11 bis B13): E-Werte in einer Tabelle, ohne Begründung je Wert. KI-Selbstprüfung |
| 2026-10-14 | DEC zum unabhängigen Test: „Die SEC-J-Scores sind Experten-Urteile, keine Formel-Ergebnisse“. Bewertungsskala mit Ankern entsteht |

Die Zeile „0.22, Korrektur auf 0.90“ steht nur im Altrepo, nicht im heutigen Kanon. Sie zeigt, dass schon damals ein Urteil das Formelergebnis ersetzt hat, ohne dass die Herleitung genannt wurde.

Die E-Werte liegen bei 25 Hebeln zwischen 0,75 und 0,98, im Mittel bei 0,90. Nach den Ankern der Bewertungsskala hieße das: Alle Hebel sind mindestens günstiger als die meisten Alternativen. Die Belegprüfung stützt das nicht.

## 4. Vergleich mit C

Für C wurde am 2026-12-12 festgelegt: abgestuftes Experten-Urteil. Die Formel dient „als Orientierung und strukturelle Plausibilitätsprüfung, nicht als Rechenvorschrift“ (`LIMITATIONS.md`, Nr. 6). Offen ließ die Regel „eine nachvollziehbare Herleitung der C-Stufen und eine unabhängige Bewertung“.

Die Lösung passt auf E, reicht aber allein nicht aus. Bei C fehlt ein messbarer Maßstab. Bei E gibt es einen: Kosten lassen sich nachschlagen. Ein Gutachter wird deshalb fragen, warum sie nicht genannt werden. Für E muss zum Urteil also ein Beleg je Hebel kommen.

## 5. Optionen

| | **(a) Kostenformel gilt** | **(b) Experten-Urteil mit Skala und Beleg** | **(c) Hybrid** |
|---|---|---|---|
| Regel | E-II mit belegten Kosten und Wirkungen | E nach `RUBRIC.md`; je Hebel Vergleichsalternative, Quelle und Belegstatus | Formel für CO₂-Hebel, Skala für die übrigen |
| Scores | mit heutigen Eingaben: C11 0,69, Ø der 11 Hebel 0,77 statt 0,90; 14 Hebel noch ohne Eingaben | alle E-Werte neu zu vergeben, Ergebnis offen; wahrscheinlich niedriger | wie (a) für CO₂-Hebel |
| Gesamt-Ø SEC-J (heute 0,90) | 0,84, wenn nur die 11 Hebel ersetzt werden (Illustration, kein Vorschlag) | nicht vorhersagbar | nicht vorhersagbar |
| Durchschnitte über Domänen | nur für CO₂-Hebel möglich | eine Skala für alle, Durchschnitte bleiben sinnvoll | zwei Skalen in einem Durchschnitt, kaum vergleichbar |
| Angriffsfläche im Review | Null ab dem Median; unsichere Kosten wirken genau | „subjektiv“; begrenzt durch Anker, Quellen und unabhängige Bewerter | beide Einwände zugleich, dazu „warum zwei Methoden?“ |
| Aufwand | hoch: Kosten und Wirkung für alle CO₂-Hebel belegen, Formel umbauen | mittel: Recherche liegt für 35 Hebel als Grundlage vor | am höchsten |

## Empfehlung (nicht entschieden)

**Option (b).** Gründe:
- Sie beschreibt, was die Scores tatsächlich sind. Das steht so schon in der DEC vom 2026-10-14 und in den Limitations von Manuskript v0.2.
- Die Skala ist fertig und gilt für alle Domänen.
- Sie stellt die richtige Frage: Vergleich mit realistischen Alternativen statt mit den eigenen Hebeln.
- Der unabhängige Test nutzt dieselbe Skala und kann die Werte später prüfen.

**Dazu gehören vier Regeln:**
1. Jeder E-Wert nennt Vergleichsalternative, Quelle und Belegstatus. Kosten je Tonne CO₂ gehören dazu, wo es sie gibt.
2. Ohne Beleg gilt `?`, wie am 2026-12-01 festgelegt.
3. Die alten Werte werden nicht als Ausgangspunkt übernommen.
4. E-II bleibt höchstens als Plausibilitätsprüfung, mit korrigierten Eingaben. Die übrigen Formeln in Band 1 bis 5 bekommen einen Hinweis auf die gültige Regel.

**Grenze von (b):** Vergibt der Autor die Werte selbst oder mit KI-Hilfe, bleibt es eine Selbstbewertung. Als extern geprüft gelten sie erst nach dem Test mit unabhängigen Bewertern.

## Was nach einer Entscheidung für (b) zu tun wäre

1. Band 5, 2.1 (DE und EN) und `LIMITATIONS.md` anpassen, Hinweise in Band 1, Band 3, Entscheidungskarte und Runbook.
2. Manuskript v0.2: Definition von E im Methodenteil angleichen. v0.1 bleibt eingefroren; ob ein Corrigendum nötig ist, wird dann geprüft.
3. Über die 33 nicht tragend belegten E-Werte entscheiden (`DEC_2026-12-19_e_werte_pruefung.md`).
4. E neu vergeben, zuerst für Hebel mit brauchbaren Quellen.
