# DEC 2026-12-18: ROI-Angaben in Band 4 und E-Wert von E21

**Status:** Teil 1 (Texte) gilt mit dem Merge durch Yoka. Teil 2 (E-Werte) ist ein **VORSCHLAG, nicht entschieden**. Kein Score ist geändert.
**Betroffen:** `canon/de/04_Band4_Anwendungen_v4.2.md`, `canon/en/04_Band4_Applications_EN.md` (jeweils §2 der genannten Hebel)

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

## Teil 2: Vorschlag zum E-Wert von E21 (heute 0,90)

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

## Weiter offen

- F26: „10x Leverage“ ohne Quelle (Hebelung von Kapital, kein ROI)
- F25 §3: „Licensing-Costs -€100 Mrd“ als Indikator ohne Quelle
- Break-Even-Zeiten und Prozentwerte in §2 bis §4 dieser Hebel ohne Einzelquelle

## Prüfung

`_tools/spec_consistency_audit.py --ci` und `_tools/build_impact_references.py --validate` nach der Änderung.
