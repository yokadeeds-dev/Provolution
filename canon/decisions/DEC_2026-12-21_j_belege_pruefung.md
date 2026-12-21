# DEC 2026-12-21: Belegprüfung der J-Werte

**Status:** ✅ ENTSCHIEDEN am 2026-12-21 (Yoka, Entscheidungskarte „Vorschlag übernehmen“). Umgesetzt in `impact_master.yaml` v2.21.

**Korrektur zum Vorschlag:** Dort stand „10“ unter der Warnschwelle. Richtig sind 11, weil I35 mit 0,75 ebenfalls unter 0,80 liegt.
**Auftrag:** Yoka, 2026-12-21 („ja auch starten“), Umsetzung von `DEC_2026-12-21_belegregel_j`
**Entschieden vorab (Yoka, 2026-12-21 11:49, Entscheidungskarte):** Ein `?` bei J heißt **„Veto ungeprüft“**: kein Veto, kein Ausschluss, kein SEC-J, kein Befund. Gezählt wird „Veto geprüft bei n von 25“.
**Maßstab:** J-Anker aus `studies/SECJ_INDEPENDENT_TEST_2026-10-14/RUBRIC.md` (0 / 0,25 / 0,50 / 0,75 / 1,00), Verfahren wie `DEC_2026-12-20_s_c_belege_pruefung`.

## Zählung: 25, nicht 23

`sec_j_scores.individual_calculated` führt 25 Hebel mit eigenem J. Gutachten 3 (`manuscript/peer_reviews/Gutachten3_Blind_v0.2_2026-12-21.md`, Nr. 12) zählte 23, weil es nur das Manuskript v0.2 las: Tabelle 1 zeigt 23 J-Werte, I35 und I36 stehen in einer Zusatztabelle. Beide Zählungen sind richtig, maßgeblich ist 25.

## Vorgeschlagene Regel für J

J bekommt einen Wert, wenn eine Quelle die Verteilungswirkung des tragenden Bausteins auf benachteiligte Gruppen beschreibt (J1 Interessenkonflikt, J2 Beteiligung, J3 Verteilung, J4 Verletzlichkeit). Sonst `?`.

1. **0,50 (gemischt):** Die Quelle zeigt Nutzen und Lasten für Benachteiligte, oder eine ernste Belastung, die nach der Quelle durch Gestaltung, Beteiligung oder Regulierung abwendbar ist.
2. **0,25 und 0,00:** Die Quelle zeigt eine deutliche Verschärfung von Ungleichheit, die nach der Quelle nicht abwendbar ist. Diese Stufen lösen das Veto aus und brauchen deshalb eine Quelle, die den Hebel als Ganzes trifft.
3. **0,75 und 1,00:** Die Quelle zeigt, dass sich die Lage Benachteiligter erkennbar verbessert. „Keine Belastung gefunden“ reicht nicht. 1,00 nur, wenn Betroffene beteiligt sind.
4. Die alten Werte waren kein Ausgangspunkt.
5. Domänen-Mittel für J sind wie bei S, E und C nicht zulässig.

## Neue Werte (Vorschlag)

| Hebel | J alt → neu | Beleg | Kern |
|---|---|---|---|
| B07 | 0,90 → **0,50** | Barford & Ahmad 2021, doi 10.1007/s43615-021-00056-7 | Kreislaufwirtschaft stützt sich in Ländern mit niedrigem Einkommen auf Müllsammler in Armut, ohne Schutz; ein sozial ausgleichender Ansatz ist möglich |
| B08 | 0,85 → ? | – | keine Quelle zur Verteilungswirkung gefunden |
| B09 | 0,72 → ? | (Noponen et al. 2023, doi 10.1007/s11301-023-00345-5) | Quelle belegt Risiken nur, wenn Beschäftigte getrackt werden; zum Materialfluss selbst nichts |
| B10 | 0,88 → **0,50** | Morais et al. 2022, doi 10.1088/1748-9326/ac6b49 | Lebensunterhalt von Müllsammlern hängt daran; Formalisierung kann helfen, scheitert aber oft |
| B11 | 0,78 → ? | (McDowall et al. 2023, doi 10.1007/s10584-022-03478-w) | Jobverluste in CO₂-intensiven Branchen treffen verwundbare Regionen; ob H₂-Direktreduktion Jobs hält oder verlagert, zeigt die Quelle nicht |
| B12 | 0,75 → ? | (Rosegrant & Msangi 2014, doi 10.1146/annurev-environ-031813-132233) | Biokraftstoffe aus Nahrungspflanzen erhöhen Lebensmittelpreise und treffen Arme. Ohne festgelegte Menge und Herkunft nicht einstufbar. **Hinweis:** Die Quelle deutet auf höchstens 0,50, bei großer Menge auf ein Veto |
| B13 | 0,92 → ? | – | keine Quelle zur Verteilungswirkung gefunden |
| C11 | 0,85 → **0,50** | Brannstrom et al. 2021, doi 10.1016/j.erss.2021.102344; Mang-Benza & Baxter 2021, doi 10.1016/j.erss.2021.102301 | Windparks: Zustimmung und Nutzen hängen an Beteiligung, Landrechten und Erträgen; ausschließende Beteiligung ist dokumentiert. **Knapp:** Fallstudien, keine globale Übersicht gelesen |
| C12 | 0,82 → **0,50** | Banza Lubaba Nkulu et al. 2018, doi 10.1038/s41893-018-0139-4 | Kobalt aus Kleinbergbau belastet Kinder in Kolwezi schwer; die Autoren nennen Formalisierung und transparente Lieferketten als Voraussetzung. **Knapp:** Wer die Belastung als nicht abwendbar liest, kommt auf 0,25 und damit auf ein Veto |
| C13 | 0,88 → **0,50** | Calver & Simcock 2021, doi 10.1016/j.enpol.2021.112198 | Laststeuerung kann Gerechtigkeit fördern oder regressiv wirken, je nach Gestaltung |
| C14 | 0,95 → **0,50** | Sunter et al. 2019, doi 10.1038/s41893-018-0204-z | Dachsolar erreicht Haushalte mit Minderheitenhintergrund deutlich seltener; Nutzen für netzferne Arme ist plausibel, aber hier nicht gelesen belegt |
| D15 | 0,90 → **0,50** | Wekesah et al. 2019, doi 10.1080/14735903.2019.1567245 | Mehr Einkommen und Ernährungssicherheit für Frauen, aber mehr Arbeit, Enteignungsrisiko und geringere Übernahme durch Frauen |
| D16 | 0,88 → **0,50** | Jindal et al. 2008, doi 10.1111/j.1477-8947.2008.00176.x | Höhere lokale Einkommen, aber unsichere Landrechte und Risiko, den Zugang zum Wald zu verlieren |
| D17 | 0,92 → ? | – | keine Quelle zur Verteilungswirkung gefunden |
| D18 | 0,94 → **0,50** | Horst et al. 2017, doi 10.1080/01944363.2017.1322914 | Nutzen für Benachteiligte möglich, aber Verdrängung und Vorteile für Besserverdienende belegt |
| D19 | 0,85 → ? | – | keine Quelle zur Verteilungswirkung gefunden |
| I33 | 0,88 → ? | – | keine Quelle zur Verteilungswirkung der fünf Bausteine gefunden |
| I34 | 0,85 → ? | – | STUB, keine Quelle |
| I35 | 0,82 → **0,75** | Jones et al. 2005, doi 10.1136/ip.2004.007252; Morency et al. 2012, doi 10.2105/ajph.2011.300528 | Niedrigere Geschwindigkeit senkt Unfälle von Kindern zu Fuß und die Ungleichheit dabei; ärmere Viertel tragen mehr Verletzte. **Knapp:** Quellen betreffen Verkehrsberuhigung, nicht ISA im Fahrzeug |
| I36 | 0,88 → ? | – | keine Quelle zur Verteilungswirkung gefunden |
| J01 | 0,85 → ? | – | keine Quelle zur Wirkung auf bezahlbaren Wohnraum gefunden |
| K01 | 0,92 → **0,50** | Karpowicz et al. 2024, doi 10.3390/d16090574 | Mangroven bringen Einkommen und Küstenschutz, lokale Gemeinden bleiben in Kohlenstoffprojekten aber meist außen vor |
| K02 | 0,90 → ? | – | keine Quelle zur Verteilungswirkung gefunden |
| K03 | 0,88 → ? | – | keine Quelle zur Verteilungswirkung gefunden |
| K04 | 0,90 → ? | – | Konflikt mit Landwirten belegt (Schuerch et al. 2022), zur Lage Benachteiligter nichts |

Quellen in Klammern stützen keinen Wert, sie begründen nur den Hinweis.

## Domänen-Mittel und E21-Anker

`domain_batch.mean_j` für A, E, F, G, H (0,90 bis 0,93) und „E21 J = 0,95 als Justice-Anker“ haben keine Quelle und sind Mittelwerte. Vorschlag: auf `null`, alte Werte unter `mean_j_bis_v2_19`.

## Folgen

| Kennzahl | vorher | Vorschlag |
|---|---:|---:|
| Belegte J-Werte | 25 geführt, ohne Beleg | **11 von 25** |
| Veto geprüft | 25 | **11 von 25**, keine Auslösung; 14 ungeprüft |
| J unter Warnschwelle 0,80 | 3 (B09, B11, B12) | **11** (zehn mit 0,50, dazu I35 mit 0,75); B09, B11, B12 jetzt `?` |
| C11 SEC-J | 0,69 | **0,64**, weiter „bedingt tragfähig“ (0,60 bis 0,79) |
| Hebel mit SEC-J | 1 | 1 |

Die Warnschwelle 0,80 liegt über dem Anker 0,50 („neutral oder gemischt“). Mit Ankerstufen fällt jeder gemischte Hebel darunter. Ob die Schwelle bleibt, wäre eine eigene Frage.

## Grenzen

- Schnellrecherche über OpenAlex, gelesen wurden Zusammenfassungen. Banza Lubaba Nkulu 2018 ist über PubMed Central gelesen. Keine Quelle ist im Volltext gegen den Wert geprüft. Elsevier-Seiten waren nicht erreichbar.
- Keine Quelle misst J selbst. Die Einstufung ist ein KI-gestütztes Urteil und bis zum unabhängigen Test Selbstbewertung.
- „? “ heißt „nicht belegt“, nicht „gerecht“ oder „ungerecht“.
