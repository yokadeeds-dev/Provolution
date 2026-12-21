# Gutachten 3: KI-Blind-Review des konsolidierten Entwurfs v0.2

**Datum:** 2026-12-21
**Gegenstand:** `manuscript/MANUSCRIPT_CONSOLIDATED_v0.2.md`, Stand vor den Korrekturen vom selben Tag
**Charakter:** KI-Selbstprüfung, kein unabhängiges Review
**Empfehlung:** reject in der vorliegenden Form

## Verfahren

1. Anonymisierte Arbeitskopie: Autorblock, Einreichungshistorie (Zeitschrift, Manuskriptnummer) und Repo-Adresse entfernt. Die Namen des Rahmenwerks blieben stehen.
2. Lesedurchgang durch eine getrennte KI-Instanz, die nur diese Kopie las: kein Repo, keine Websuche, keine früheren Gutachten.
3. Gegenprüfung durch die auftraggebende Sitzung: Rechnungen nachgerechnet, Tabellen gegen Fließtext abgeglichen, Schwellen gegen die PS-U-2.0-Spec geprüft, Literaturangaben gegen OpenAlex.

**Grenzen der Blindheit:** Der Lesedurchgang lief in derselben Arbeitsumgebung und kann Arbeitsanweisungen mit Projektbezug geladen haben. Die gegenprüfende Sitzung kannte Autor und `canon/STATUS.md`. Beide Instanzen sind dasselbe Sprachmodell; Aussagen „aus dem Gedächtnis“ bestätigen sich deshalb nicht gegenseitig.

## Kernbehauptung

SEC-J sei ein einheitlicher, reproduzierbarer und falsifizierbarer Prüfstandard für Klimamaßnahmen, und 49 Hebel ergäben ein Brutto-CO₂-Potenzial von −40,32 Gt/Jahr (simuliert netto −31,6).

## Trägt die Methode die Behauptung?

Nein, in drei Punkten nicht.

- **Instrument:** SEC-J ist für 1 von 49 Hebeln berechenbar. Ein Ranking ist damit nicht möglich. Alle Einstufungen stammen von einem Rater, ohne Reliabilitätstest.
- **Potenzialzahlen:** −40,32 ist die Summe von sieben Domänenwerten. Abzugsregel und Monte-Carlo-Simulation stehen nicht im Manuskript.
- **Verbindung:** Der Prüfstandard wählt die Hebel nicht aus, deren Potenzial berichtet wird. Die beiden Beiträge stehen unverbunden nebeneinander.

Tragfähig wäre der Text als Methoden- oder Protokollvorschlag mit einer als ungeprüft gekennzeichneten Potenzialabschätzung.

## Befunde

Stand: „behoben“ heißt in v0.2 am 2026-12-21 korrigiert, für v0.1 in `canon/en/CORRIGENDUM_2026-12-21.md` festgehalten.

### Blockierend

| Nr | Stelle | Problem | Verbesserung | Stand |
|---|---|---|---|---|
| 1 | Abstract, §7 Punkt 1 | „enables cross-domain comparison and ranking“ bei einem einzigen bewerteten Hebel | Als Methoden- oder Protokollarbeit zuschneiden; Ranking-, Standard- und Reproduzierbarkeitsaussagen streichen | offen |
| 2 | §3.1 | Schwellentabelle war das Schema von v0.1 (unter 0,70 „Insufficient“); C11 = 0,69 wäre damit nicht verifiziert. Die PS-U-2.0-Spec führt andere Schwellen | Kanon-Schwellen einsetzen | behoben: C11 ist „bedingt tragfähig“ |
| 3 | Tab. 1 und 2 | Domänenwerte folgen nicht aus den Hebelwerten: B 31,6 → 14,6; C 20,1 → 12,3 (weniger als C11 allein mit 15); D 9,17 → 5,17. Überlappung zwischen Domänen (B07 gegen J01, I33; Hanf in B08, D17, C-2026-008) nicht behandelt | Abzugsregel in den Text; Spalte „Nettobeitrag zur Summe“ je Hebel | offen; die Regel liegt in `canon/data/overlap_matrix.yaml` |
| 4 | Abstract, §5.1, §5.4, §7 | Monte-Carlo nicht beschrieben: keine Verteilungen, Laufzahl, Korrelationen; „scenario B“, „net“, „50% implementation stress test“ undefiniert | Eigener Methodenabschnitt mit Eingabetabelle und Code-Stand | offen; Code in `studies/CO2_BILANZ_2026-05-28/` |
| 5 | §2.2, §2.3 gegen §3.1 | Definition: notwendige Bedingungen, „failing the sufficiency test is rejected outright“. Score: ausgleichende Summe. S = 0 mit E = C = J = 1 ergibt 0,70; E = 0 kann 0,75 erreichen. Nur J hat ein Veto. Ordinale Stufen werden wie Intervallwerte addiert | Mindestschwellen für S, E, C oder die konjunktive Definition aufgeben; Skalenniveau begründen | offen |
| 6 | §3.1, §6.1 Nr. 5, §6.2 | Ein Rater; Skalenanker und S/E/C je Hebel nicht abgedruckt (zu 0,69 passt nur E = 0,75 und S + C = 1,25); kein Ratertest. „more transparent and reproducible“ unbelegt | Anker und Einzelwerte mit Quelle abdrucken; Ratertest mit mindestens zwei unabhängigen Ratern, gewichtetes Kappa oder Krippendorffs Alpha | offen; Protokoll geplant, `studies/SECJ_INDEPENDENT_TEST_2026-10-14/` |

### Wesentlich

| Nr | Stelle | Problem | Verbesserung | Stand |
|---|---|---|---|---|
| 7 | Kopf, Supplement | „where they differ, those files win“ stellt ein veränderliches Repository über den Text. Supplement-Pfade `10_ENGLISH/…` und `04_CONTENT_LEVERS/…` existieren nicht. Undefiniert: „soft effects“, „band-4“, „PS-U 2.0“, „SEC_total“, „equity_score“, „K, U, I_total“ | Eingefrorenen Stand mit Tag oder DOI zitieren; Begriffe definieren | Pfade behoben, Rest offen |
| 8 | Abstract, §2.4, §5.1 | CO₂-Potenzial wird auf 57,7 Gt CO₂eq bezogen (69,9 %). Die globalen CO₂-Emissionen liegen aus dem Gedächtnis bei rund 41 bis 42 Gt. Der „business-as-usual“-Verlauf ist ein konstanter Wert von 2024; ein Zieljahr fehlt | CO₂ gegen CO₂-Baseline oder durchgehend CO₂eq; Zieljahr nennen; Senken getrennt von Minderung | offen |
| 9 | B07, D16, §5.2 | B07 −23 Gt: Das Repo setzt 45 % von rund 51 Gt, also die adressierbaren Emissionen, als Potenzial. Quelle [10] wird nur für den Anteil zitiert; ihre Kurzfassung nennt für fünf Bereiche (Zement, Aluminium, Stahl, Kunststoffe, Ernährung) 9,3 Gt CO₂e im Jahr 2050 (nachgeschlagen 2026-12-21). D16 −5 Gt liegt am oberen Rand der bekannten Spannen. [12] ist ein Kostenbericht und trägt −12,3 Gt nicht. „38% of global emissions“ ohne Quelle | Jeden Hebel über 1 Gt im Text herleiten (Quelle, Jahr, Systemgrenze) | offen |
| 10 | §5.2, §6.4 Nr. 1 | Fließtext gegen Tabelle: Domäne D „−7.85“ gegen −5,17; K „−1.31“ gegen −0,95; Domäne E „batch average (0.93)“ gegen „n/c“; I + J „−3.3“ gegen −4,3 | Absätze aus denselben Daten erzeugen wie die Tabellen | behoben |
| 11 | §5.1 | „total potential including soft effects −68.82 Gt/year, 119%“ ist im Text nicht hergeleitet | Herleiten oder streichen | offen |
| 12 | Abstract, Tab. 1 | „No lever triggers the J-veto“: Einzelne J-Werte gibt es für 23 von 49 Hebeln; sie fehlen für A, E bis H und die Community-Hebel, darunter E21 „Justice Mechanisms“. Die YAML-Datei führt für A und E bis H Domänen-Mittel (0,90 bis 0,93), das Manuskript zeigt sie nicht. „equity_score“ undefiniert | „0 von 23 einzeln bewerteten“; Herkunft und Skala von J offenlegen | offen |
| 13 | §6.1 Nr. 5 | Gewichts-Sensitivität gilt für den früheren Stand. Für C11 wechselt die Klasse schon bei 0,05 Gewichtsverschiebung von C zu J (0,69 → 0,7075) | Neu rechnen oder streichen; Variation der Scores ergänzen | offen |
| 14 | §4.1, §4.4 | Methodenteil beschreibt „explicit calculation of S, E, C“ und Vollprüfung auf Konsistenz; angewandt wurden Urteile mit Beleg bei 5, 5 und 12 Hebeln. Nenner 43 unerklärt. Ressourcendaten R(M) fehlen | §4 auf das tatsächliche Verfahren umschreiben | offen |
| 15 | §3.5 | Falsifikation nicht prüfbar: W_min nirgends beziffert; F1 verlangte SEC-J ≥ 0,70; F2 übersieht, dass C oder J den Score zu Recht senken können; F3 undefiniert | W_min angeben; prüfbare Vorhersagen formulieren | Schwelle in F1 auf 0,60 angepasst, Rest offen |
| 16 | §3.1, §4.3, Tab. 1 | Aufnahme ab „SEC_total ≥ 0.82“, aber alle Community-Hebel haben n/a oder n/c. C-2026-008 trägt −3 Gt (7,4 % der Summe). I35/I36 „with own SEC-J scores“, Tabelle zeigt n/c | Aufnahmestatus unter SEC-J neu ausweisen | Satz zu I35/I36 behoben, Rest offen |
| 17 | §4.2, §5.3 | §4.2-Tabelle ergibt 35, Text sagte 40. E und F als „implementation“, in den Tabellen aber nicht summiert. „G27–H32: Four enabler measures“ sind sechs | Aus dem aktuellen Bestand neu schreiben | behoben |
| 18 | §7 Punkt 2 | „The 49 Provolution levers yield“: In die Summe gehen 24 Hebel ein. B und C tragen 66,7 % | Zahl der beitragenden Hebel und Konzentration nennen | offen |
| 19 | §5.5 | Agentic: Mittel +8,7 % bei Spanne +5,3 bis +8,4 %; A01 (0,99) mit +5,3 % läge über 1,0 | Aus Ergebnissen und Conclusion entfernen, bis neu gerechnet | als widersprüchlich gekennzeichnet; Einzelwerte fehlen im Repo |
| 20 | §5.6 | Business Case: 5 × 84 Mio. = 420 Mio. bei 500 Mio. Einsatz, also −16 % und rund 6 Jahre; angegeben +78 % und 2,4 Jahre. 80 Mrd. €/Jahr „sufficient“ gegen 4,5 Bio. €/Jahr | Streichen oder herleiten | als nicht belegt gekennzeichnet |
| 21 | §5.4 | „Full Decarbonization“ gegen netto 54,8 % der Baseline (alle Gase netto 70,4 %). Phase 1 (2025 bis 2027) ist weitgehend vorbei | Überschrift und Zeitachse anpassen, Restemissionen nennen | offen |
| 22 | §3.3, §6.4 Nr. 2 | „±5% tolerance band“ für alle Schätzungen gegen ein Simulationsintervall von rund ±20 %. Replikationstoleranz ±0,05 ist kleiner als eine Skalenstufe (0,0625 bei E, 0,075 bei S und C) | Bandbreite je Hebel; Übereinstimmung über Kappa oder Alpha | offen |
| 23 | Kopf, §3.1, §6.4 Nr. 5 | Vier Gewichtungen in acht Monaten, keine Vorregistrierung. „Competing Interests: None“, obwohl Entwickler, einziger Rater und Urheber der Hebel A01 bis A06 zusammenfallen. KI-Einsatz steht nur im Statuskasten | Protokoll vor dem Ratertest festschreiben und registrieren; intellektuellen Interessenkonflikt und KI-Einsatz erklären | offen |

### Optional

| Nr | Stelle | Problem | Stand |
|---|---|---|---|
| 24 | §5.1, Tab. 1a, 2a | Legacy-Statistik: 0,914 passt nur zu n = 35; „29 of 40“ sind 29 von 36; Domäne A 0,927 statt 0,94 | behoben (nachgerechnet) |
| 25 | Kopf, Fußzeile | Datum 2026-12-12 bei Werten vom 20.12.; Fußzeile „Draft v0.1“ | behoben |
| 26 | §1.2, §6.3, Literatur | Keine MCDA-Literatur; [13] nie zitiert; Hanf-Review fehlt im Verzeichnis. Aus dem Gedächtnis: Drawdown modelliert Wechselwirkungen; IEA nennt rund 30 Mio. neue und 5 Mio. entfallende Stellen, nicht +40 / −15 Mio. | offen |
| 27 | §2.1, §6.4 Nr. 5, Tab. 1 | „Universally applicable“ ohne Anwendung außerhalb des Klimas; Flag bei J < 0,40 neben dem Veto bei 0,50 unerklärt; IDs nicht fortlaufend (B11/C11, E22/F22) | offen |

## Was trägt und bleiben sollte

1. Belegpflicht für S, E und C mit „n/c“ statt aufgefüllter Werte; kein Mittelwert über einen einzigen Wert.
2. Befähigende Domänen werden gezeigt, aber nicht summiert; „potential, not a forecast“; Brutto, Netto und Stresstest getrennt.
3. J als nicht ausgleichbares Veto mit Warnstufe; Gewichte offen als normative Wahl benannt.
4. Offener Prüfstatus: nicht extern begutachtet, KI-Audits keine unabhängige Prüfung, Ratertest als „planned, no data“ ausgewiesen.
5. Pflicht-Fallstudie eines Fehlschlags je Hebel; Tabellen aus einer Datenquelle erzeugt; Altwerte als Altwerte markiert.

## Gegenprüfung

- Alle Rechnungen der Befunde 3, 5, 6, 10, 13, 17 bis 20, 22 und 24 nachgerechnet; sie stimmen.
- Befund 2 berichtigt: Der Lesedurchgang wertete C11 als „nicht verifiziert“. Das folgt aus der v0.1-Tabelle, nicht aus dem Kanon.
- Befund 12 ergänzt: Domänen-Mittel für J liegen in `canon/data/impact_master.yaml` vor.
- Literatur: Die fünf DOIs lösen auf die genannten Arbeiten auf, [2] und [14] sind gefunden. [6], [7], [10] und [12] führt OpenAlex nicht (Bücher und Berichte); das ist kein Negativbefund.

## Nicht geprüft

- Volltexte der Quellen. Nachgeschlagen ist nur die Zahl 9,3 Gt aus der Kurzfassung von [10]; die übrigen Aussagen zu Quellen in den Befunden 8, 9 und 26 sind Gedächtniswissen.
- Monte-Carlo-Code, Überlappungsmatrix und YAML-Dateien im Lesedurchgang (bewusst nicht geöffnet).
- Neuheit gegenüber der Literatur.
- Ob die Community-Einreichungen von Dritten stammen.
- Stil und Sprache.

## Gesamtempfehlung

**reject in der vorliegenden Form.** Das Prüfinstrument liefert einen einzigen Wert, und die Kopfzahlen sind aus dem Manuskript weder herleitbar noch mit dem Instrument verbunden. Sind die Befunde 1 und 3 bis 6 behoben (Zuschnitt als Methodenvorschlag, Simulation und Abzugsregel dokumentiert, Ratertest), ist eine Neueinreichung realistisch.
