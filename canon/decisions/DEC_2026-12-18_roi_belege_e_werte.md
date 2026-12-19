# DEC 2026-12-18: ROI-Angaben in Band 4 und E-Wert von E21

**Status:** Teil 1 (Texte) gilt mit dem Merge durch Yoka. Teil 2 (E-Werte) ist **entschieden**: Yoka hat am 2026-12-18 Option A für alle acht Hebel gewählt. Umsetzung in Teil 3, gültig mit dem Merge durch Yoka.
**Betroffen:** `canon/de/04_Band4_Anwendungen_v4.2.md`, `canon/en/04_Band4_Applications_EN.md`, `canon/data/impact_master.yaml` v2.13, `canon/de/HEBEL_KATALOG_v1.0.md` v1.16, `canon/STATUS.md`, Band 5 (DE und EN), `manuscript/MANUSCRIPT_CONSOLIDATED_v0.2.md`

## Teil 1: ROI-Angaben

Nach E21 (`DEC_2026-12-18_just_transition_querschnitt.md`) wurden die übrigen Angaben geprüft. F25 und H31 kamen dazu, weil dort derselbe Fehler mit anderem Faktor stand. Für keine Angabe fand sich ein Beleg. Die Investitionssummen bleiben als Szenario-Annahmen stehen.

| Hebel | Gestrichen | Vergleichswert mit Quelle | Grenze des Vergleichs |
|---|---|---|---|
| E20 | €50 Mrd Widerstands-Kosten, 10x | keiner; [Skarzauskiene et al. 2025](https://www.frontiersin.org/articles/10.3389/fclim.2025.1680125): systematische Verfahren zur Wirkungsmessung sind selten | – |
| F23 | €10 Mrd ineffiziente Forschung, 10x | [US DOE 2017](https://www.energy.gov/sites/prod/files/2017/11/f46/Aggregate%20ROI%20impact%20for%20EERE%20RD%20-%2010-31-17%20%28002%29%20-%2011-17%20%28optimized%29.pdf): 11:1 bei 7 % Diskontierung | ausgewählte Programme, nicht Priorisierung; Auftraggeber ist das Ministerium selbst |
| F24 | €50 Mrd Re-Invention, 10x | keiner gefunden | – |
| F25 | €100 Mrd Licensing, 50x | [EU-Kommission 2021](https://digital-strategy.ec.europa.eu/en/news/commission-publishes-study-impact-open-source-european-economy): rund €1 Mrd zu €65–95 Mrd | Software allgemein; Wirtschaftswirkung, keine Lizenzersparnis |
| G27 | €500 Mrd Fehl-Allokation, 10x | [WMO 2021](https://wmo.int/node/13697): über 25 | Wetterdaten, nicht Emissionen |
| H31 | €1 Billion Compliance-Costs, 100x | keiner gefunden | – |
| H32 | €200 Mrd Duplications, 10x | [IETA/CPLC 2019](https://www.ieta.org/initiatives/modelling-the-economic-benefits-of-article-6/): rund $250 Mrd pro Jahr in 2030 | Modell-Potenzial; Markt-Kooperation, nicht UN-Koordination |

## Teil 2: Vorschlag zum E-Wert von E21 (damals 0,90)

**Problem:** Der Wert stützte sich auf den gestrichenen 10x ROI. E fragt, ob eine Maßnahme bei gleicher Wirkung weniger Ressourcen braucht als Alternativen (Band 1, 2.2).

**Was belegt ist:** Programme dieser Art erreichen messbare Wiederbeschäftigung (EGF 2014–2020: 60 %). Laut derselben Evaluation ist unklar, ob sie besser wirken als andere Arbeitsmarkt-Maßnahmen ([SWD(2021) 381](https://edz.bib.uni-mannheim.de/www-edz/pdf/swd/2021/swd-2021-0381-en.pdf)). Genau dieser Vergleich fehlt für E.

| Option | E | SEC (S 0,85 · C 0,83) | SEC-J JUSTICE (J 0,95) | Begründung |
|---|---:|---:|---:|---|
| **A (Empfehlung)** | `?` | nicht ausweisbar | nicht ausweisbar | Regel vom 2026-12-01 (`DEC_2026-12-01_pf_canon_klarstellungen.md`, Nr. 1): Einzelwerte brauchen Beleg, `?` bei fehlender Information |
| B | 0,50 | 0,73 | 0,83 | vorläufig „durchschnittlich“, angelehnt an die Skala des unabhängigen Tests (`RUBRIC.md`) |
| C | 0,90 | 0,86 | 0,89 | unverändert, gekennzeichnet als Autoren-Urteil ohne Beleg |

SEC ist in Band 4 der Mittelwert aus S, E und C. SEC-J JUSTICE ist 0,25·S + 0,15·E + 0,20·C + 0,40·J. Das J-Veto ist in keiner Option berührt.

**Warum A:** Die Regel gilt schon. Ein niedrigerer Wert wäre ebenso wenig belegt wie der heutige. Fehlender Beleg heißt nicht, dass die Maßnahme ineffizient ist.

**Folgen von A:** E20, F23, F24, F25, G27, H31 und H32 haben dasselbe Problem (E zwischen 0,88 und 0,95). Nur E21 zu ändern, würde die Hebel ungleich behandeln. Betroffen wären auch der Durchschnitt 0,895 in Band 4 und die Domain-Durchschnitte E, F, G und H in `impact_master.yaml`. Eine Umsetzung gehört deshalb in einen eigenen PR für alle acht Hebel.

## Teil 3: Umsetzung von Option A

`?` heißt „nicht belegt“. S, C und J sind unverändert.

| Hebel | E alt → neu | SEC-Score alt → neu |
|---|---|---|
| E20 | 0,88 → `?` | 0,85 → nicht berechenbar |
| E21 | 0,90 → `?` | 0,86 → nicht berechenbar |
| F23 | 0,92 → `?` | 0,90 → nicht berechenbar |
| F24 | 0,90 → `?` | 0,88 → nicht berechenbar |
| F25 | 0,93 → `?` | 0,91 → nicht berechenbar |
| G27 | 0,92 → `?` | 0,92 → nicht berechenbar |
| H31 | 0,95 → `?` | 0,91 → nicht berechenbar |
| H32 | 0,92 → `?` | 0,90 → nicht berechenbar |

| Kennzahl | Alt | Neu |
|---|---|---|
| Ø SEC Domäne E / F / G / H (Band 4) | 0,86 / 0,90 / 0,92 / 0,91 | nicht berechenbar |
| Ø SEC-J Domäne E / F / G / H (Batch) | 0,93 / 0,90 / 0,90 / 0,90 | nicht berechenbar |
| Ø SEC Band 4 | 0,895 (30 Hebel) | 0,90 (22 Hebel; ungerundet 0.899) |
| Gesamt-Ø SEC-J | 0,90 (25 + 5 Batch) | 0,90 (25 + 1 Batch; ungerundet 0,9004) |
| Top 10 nach SEC | G27 auf Platz 8 | G27 entfällt, C13 (0,91) rückt auf Platz 10 |

**Vorgehen:**
- **Domain-Durchschnitte:** Fehlt einem Hebel der Domäne E, wird kein Durchschnitt ausgewiesen. Sonst stünde in F oder H ein einzelner Hebel für die ganze Domäne.
- **Batch-Werte SEC-J:** Sie wurden nie aus Einzelwerten berechnet, enthalten laut Formel aber E. Ohne belegtes E sind sie nicht haltbar. Die J-Durchschnitte bleiben.
- **Ø SEC Band 4:** 3-Achsen-Mittel der 22 Hebel mit E-Wert. Für B, C und D aus S, E und C in `impact_master.yaml` gerechnet, weil Band 4 dort nur noch SEC-J ausweist. So nachgerechnet ergeben die alten 30 Werte 0,897; die bisher genannten 0,895 sind damit nicht exakt reproduzierbar.
- **Der neue Durchschnitt ist kein besseres Ergebnis.** Er beruht auf weniger Hebeln und ist mit 0,895 nicht direkt vergleichbar.

**Nicht geändert:** CO₂-Werte, J-Veto, Warnschwellen, die als historisch markierten Tabellen in Band 5 Anhang A, das eingereichte Manuskript v0.1 und datierte Corrigenda.

**Was ein `?` wieder ersetzt:** ein Vergleich der Kosten mit realistischen Alternativen bei gleicher Wirkung, mit Quelle.

## Weiter offen

- E-Werte der übrigen Hebel (etwa E19, E22, F26, H30) wurden hier nicht auf Belege geprüft. Nachgeholt in `DEC_2026-12-19_e_werte_pruefung.md`.
- F26: „10x Leverage“ ohne Quelle: erledigt 2026-12-19, gestrichen
- F25 §3: „Licensing-Costs -€100 Mrd“ als Indikator ohne Quelle: erledigt 2026-12-19, gestrichen
- Break-Even-Zeiten und Prozentwerte in §2 bis §4 dieser Hebel ohne Einzelquelle

## Prüfung

`_tools/spec_consistency_audit.py --ci` und `_tools/build_impact_references.py --validate` nach der Änderung.
