# Provolution — Limitations & Anticipated Critiques

**Stand:** 2026-05-29 · **Charakter:** offene Selbst-Kritik (antifragil) · **Companion zu:** [`canon/STATUS.md`](STATUS.md)

Dieses Dokument benennt die **stärksten Einwände** gegen Provolution/Probatio Systemica — und beantwortet sie. Das ist Absicht, nicht Schwäche: Ein Framework, dessen Kern **Antifragilität** ist (Stress als Information, J-Veto), muss seine eigene Angriffsfläche **offen besitzen** statt verstecken. Wer hier eine Lücke findet, liefert genau den Input, den das System zum Stärkerwerden braucht.

Dies ist **kein** Versuch, die Komplexität für ein breites Publikum zu glätten. Zielpublikum sind Reviewer und Forschende. Wo ein Einwand berechtigt ist, wird er eingeräumt und verortet — nicht weggeredet.

> **Note for external readers (EN):** This file openly states the strongest critiques of the framework and our responses. It is deliberate, not defensive: a framework whose core is *antifragility* must surface its own attack surface. Concedes what is true, scopes each claim, and points to where it is handled. Authoritative values: [`canon/STATUS.md`](STATUS.md).

---

## 1. „Einzelautor, kein externes Peer Review"

**Einwand:** Das ist das Framework einer Einzelperson, nicht von der Fachgemeinschaft validiert.

**Antwort:** Eingeräumt und offen ausgewiesen — Preprint / living document, bei *Earth System Governance* abgelehnt (Desk Rejection, 2026-06-22) und derzeit nicht eingereicht, **nicht extern peer-reviewed** (STATUS.md §4). Die internen Prüfläufe („Probatio Familia") sind als **selbst-administriert** gekennzeichnet, nicht als unabhängiges Review (§4). Gegengewicht: das Framework ist **explizit falsifizierbar**, vollständig dokumentiert, CC0/OHL-lizenziert und **forkbar zur unabhängigen Replikation**. Eine früher genannte Reliabilitäts-Studie (Inter-Rater + Blind-Retest, N=10) ist **im Repo nicht auffindbar und daher zurückgezogen** (Prüfung 2026-10-14, STATUS.md §4); ein unabhängiger SEC-J-Test ist als Arbeitspaket 2 der Roadmap geplant (`canon/decisions/DEC_2026-10-14_roadmap_external_validation.md`). **Externe Replikation ist ausdrücklich erwünscht.**

## 2. „−30,88 Gt (53,5 % der globalen Emissionen) — das ist Überclaiming" (bis 2026-12-21: −29,22 Gt, 50,6 %; bis 2026-12-20: −40,32 / −68,82 Gt, 69,9 % bzw. 119 %)

**Einwand:** Ein Potenzial von rund der Hälfte der globalen Emissionen (früher 70 % bzw. 119 %) klingt nach Überclaiming.

**Antwort:** Diese Werte sind **gescreente technisch/systemische Potenziale unter definierten Annahmen — keine Prognosen** und keine sofort realisierbaren Jahres-Reduktionen (STATUS.md §2). Sie enthalten Overlaps, Constraints und Unsicherheitsbänder. Die **realistische Netto-Größe** sind die Monte-Carlo-Mediane: **−16,7 Gt CO₂/Jahr** (Szenario B) bzw. **−2,9 Gt/Jahr** im 50 %-Umsetzungs-Stresstest — beide deutlich unter dem Potenzial-Ceiling (alle Treibhausgase: −27,2 Gt CO₂eq/Jahr, Szenario B). Die 53,5 % (Baseline 57,7 Gt CO₂eq, 2024, UNEP) bezeichnen ein Potenzial-Maximum (inkl. aktiver Sequestrierung), nicht eine erwartete Realisierung. Der Wert ist als Potenzial markiert, nicht als Vorhersage.

## 3. „‚Scientific Framework' und ‚Mathematische Validierung' trotz fehlendem Peer Review = Selbstzertifizierung"

**Einwand:** Starke Begriffe ohne externe Bestätigung.

**Antwort:** „Scientific" bezieht sich auf die **Methode** (falsifizierbar, formalisiert, dokumentiert, an GHG Protocol / IPCC AR6 ausgerichtet — angewandt, nicht formal zertifiziert), nicht auf den Peer-Review-Status, der offen als ausstehend ausgewiesen ist. „Mathematische Validierung" meint die **interne** Theorie↔Praxis-Korrelation (r=0,94); `co2_master.yaml → validation_approach.internal` nennt sie ausdrücklich „internal", external = Vergleich mit Sektor-Studien (IEA, McKinsey, Drawdown). Kein Anspruch auf externe Validierung — diese ist eingeladen.

## 4. „Die internen ‚PF'-Audits laufen in der eigenen KI-Umgebung — das ist zirkulär"

**Einwand:** Selbst-administrierte Audits in eigenen Gemini-Gems prüfen sich selbst.

**Antwort:** Vollständig offengelegt (STATUS.md §4): die Probatio-Familia-Läufe sind **strukturierte Selbst-Prüfung, kein unabhängiges Review** — und werden nirgends als solches verkauft. Ihr Nutzen ist Disziplin (Annahmen-Offenlegung, Drift-Erkennung), nicht externe Legitimation. Die Trennung *neutrales Prüf-Framework (Probatio Systemica)* vs. *Anwendung (Provolution)* macht zudem Kritik an einer Ebene möglich, ohne die andere zu verwerfen.

## 5. „Die SEC-J-Gewichte sind willkürlich; warum zählt Gerechtigkeit nur 0,15?"

**Einwand:** Wer legt 0,30/0,25/0,30/0,15 fest, und warum ist J so niedrig?

**Antwort:** Die Gewichte sind eine **explizite, dokumentierte und diskutierbare Wertentscheidung** (`framework_extensions_v2.0_SECJ.md`), kein verstecktes Axiom. Entscheidend: **J wirkt primär über das harte Veto (J<0,50 → SEC-J=null), nicht über sein Komposit-Gewicht** — geringes Gewicht ≠ Abwertung, sondern Arbeitsteilung zwischen Feinabstufung (Gewicht) und Sperrschwelle (Veto). Für gerechtigkeits-primäre Maßnahmen existiert der **JUSTICE-Modus** (J=0,40). Sensitivität: ±20 %-Parametervariation ändert den Gesamtwert um <±15 % (`co2_master.yaml → validation_approach.sensitivity`). Die **Gewichts**-Sensitivität ist separat quantifiziert ([`studies/SENSITIVITY_2026-05-30/`](../studies/SENSITIVITY_2026-05-30/SENSITIVITY_REPORT.md)): in plausibler Nachbarschaft < 0,5 Pp. Δ Ø SEC-J, 0 Verdict-Wechsel, J-Veto gewichtsinvariant.

## 6. „Consistency binär (1/0) ist methodisch zu grob"

**Einwand:** Eine 0/1-Konsistenz-Achse verliert Nuancen.

**Antwort:** Die frühe binäre C-Form (0/1) ist **nicht mehr in Gebrauch**. Die C-Werte in `canon/data/impact_master.yaml` sind **abgestufte Experten-Urteile** auf fünf Stufen und zählen seit 2026-12-20 nur mit einer Quelle, die den schwersten bekannten Konflikt beschreibt ([`DEC_2026-12-20_s_c_belege_pruefung`](decisions/DEC_2026-12-20_s_c_belege_pruefung.md)). Das trifft auf 12 von 43 Hebeln zu (elfmal 0,50, D19 0,25); die übrigen stehen auf `?`. **Sie sind nicht aus der Konsistenz-Matrix berechnet** und nicht extern geprüft. Die Formel `C = 1 − (K+U)/I_ges` (Konflikte K, unerfüllte Abhängigkeiten U über alle Interaktionen I_ges, Band 5 §2 und PS-U-2.0-Spec) dient als Orientierung und strukturelle Plausibilitätsprüfung, nicht als Rechenvorschrift. Die Matrix `studies/CONSISTENCY_MATRIX_2026-05-30/` macht die dokumentierten Konflikte prüfbar (nur B12 mit C* = 0,50 fällt deutlich ab), ersetzt das Urteil aber nicht. **Offen:** eine unabhängige Bewertung (z. B. im Rahmen des SEC-J-Tests, Roadmap-Arbeitspaket 2).

## 7. „Living document = bewegliches Ziel / Methoden-Drift"

**Einwand:** Wenn sich Werte und Methode laufend ändern, worauf bezieht man sich?

**Antwort:** Drift ist **kontrolliert und versioniert**, nicht chaotisch: `canon/STATUS.md` als Single Source of Truth, Changelogs in den YAMLs, DEPRECATED/SUPERSEDED-Marker, und das Lint-Tool **Probatio Consistentia** (`_tools/spec_consistency_audit.py`) für Cross-File-Konsistenz. Versionierung ist auditierbar — das ist eine Stärke, kein Mangel, und antifragil-konsistent (das System lernt sichtbar). Wer eine Inkonsistenz findet, findet sie *wegen* dieser Offenlegung.

## 8. „Hanf-Lastigkeit — Single-Material-Bias"

**Einwand:** Hanf taucht in auffällig vielen Hebeln auf; wirkt wie Lieblings-Material.

**Antwort:** Hanf ist **nicht wegen Material-Überlegenheit** gewählt, sondern wegen **Kaskaden-Effekten** (Bodenregeneration, Biodiversität, Multi-Use über die Wertschöpfungskette), die generische Naturfasern nicht in gleicher Dichte liefern. Flachs/Kenaf werden als **technische Belege** für die Machbarkeit zitiert, nicht als gleichrangige Alternativen verworfen. Wo Hanf nur 1:1-Materialersatz wäre (ohne Kaskade), wird das benannt.

## 9. „Antifragilität / Taleb-Bezug ist rhetorisch, nicht rigoros"

**Einwand:** „Antifragil" klingt gut, ist aber schwer operationalisierbar.

**Antwort:** Der Bezug ist **konkret operationalisiert**, nicht nur metaphorisch: das **J-Veto** ist der harte Mechanismus (J<0,50 → nicht zulässig), der Legitimitätsstress in eine Steuerungs-Schranke übersetzt. Der Anspruch ist eng gefasst — „Verteilungs-Backlash als Systeminformation" — mit empirischen Ankern (Gelbwesten, US-Kohleausstieg ohne Just Transition). Keine Behauptung universeller Antifragilität über das hinaus, was das Veto leistet.

## 10. „AI-Agent-Enhancement ist spekulativ"

**Einwand:** Der KI-Verbesserungs-Layer ist nicht empirisch belegt.

**Antwort:** Als **Potenzial** markiert, nicht als Messung — mit konservativen Automatisierungs-Konfidenzfaktoren (α ∈ [0,70, 0,95]). Wo Werte projiziert statt gemessen sind, ist das gekennzeichnet. Empirische Fundierung ist ein offener Punkt, kein behaupteter Stand. Der früher genannte Mittelwert (+8,7 % SEC) ist seit 2026-12-20 zurückgezogen: Er stammt aus einem älteren Stand mit 30 Anwendungen und lässt sich aus den Einzelwerten in Band 4 nicht nachrechnen.

## 11. „Potenzial ≠ Umsetzung — fehlende reale Pilotdaten"

**Einwand:** Technische Realisierbarkeit ist kein Umsetzungsnachweis.

**Antwort:** Eingeräumt. Provolution wertet **technische/systemische Realisierbarkeit** (Pilote, Forschung, Motorsport-Belege, historische Vorläufer) — bewusst, weil Großserien-Status kein Hebel-Kriterium sein soll. Der Schritt zu harter Umsetzung braucht **externe Fallstudien, Partner und reale Pilotdaten**; das ist als nächster Hebel benannt, nicht als bereits erbracht ausgegeben. Praxispiloten (H01, A01) sind Anwendungsbeispiele, keine abgeschlossenen Wirkungsnachweise.

---

## Offene Punkte (wissenschaftliche Vertiefung — noch nicht geschlossen)

Die folgenden Lücken sind durch adversariale Review-Pässe (siehe `studies/AI_AUDIT_2026-05-28/`) bestätigt und **noch nicht geschlossen**. Ihr Schließen ist echte wissenschaftliche Arbeit (Analyse, Vergleichstabelle, prädiktive Tests), kein Dokument-Edit — hier offen benannt, bevor ein Reviewer sie findet.

12. **Gewichts-Sensitivitätsanalyse (durchgeführt).** Die systematische Variation der SEC-J-Gewichte über plausible Bereiche **liegt jetzt vor**: [`studies/SENSITIVITY_2026-05-30/SENSITIVITY_REPORT.md`](../studies/SENSITIVITY_2026-05-30/SENSITIVITY_REPORT.md) (reproduzierbares Skript, 20.000 Monte-Carlo-Gewichtsvektoren, seed=42). Ergebnis: in der plausiblen Nachbarschaft (±0,10) bewegt sich Ø SEC-J nur um < 0,5 Prozentpunkte, **kein** Verdict wechselt, Ranking stabil (Spearman ρ ≥ 0,94); der J-Veto ist gewichtsinvariant (min J = 0,72 → 0 Vetos); 21/25 Hebel sind unter praktisch jeder Gewichtung TRAGFÄHIG. **Offen bleibt**: der Abgleich mit präferenzbasierten Elicitation-Verfahren (AHP/SMART) und die **Input**-Sensitivität (Variation der S/E/C/J-Scores selbst, ≠ Gewichts-Sensitivität). *(Ergänzung 2026-10-14: Sensitivität der **Eingangswerte** pro Hebel — [`studies/INPUT_SENSITIVITY_2026-10-14/`](../studies/INPUT_SENSITIVITY_2026-10-14/INPUT_SENSITIVITY_REPORT.md): Szenario-Annahmen (Umsetzung, Folgewirkungen, Rebound) dominieren vor allen Datenwerten; größter Daten-Eingang ist der Overlap in Domäne B.)*

13. **Out-of-sample-Falsifizierung (illustrative Probe vorhanden, KEINE Validierung).** Innere Konsistenz (§9) ist nicht dasselbe wie ein prädiktiver Test. Eine **illustrative retrospektive Konkordanz-Probe** (Proof-of-Concept) liegt vor: [`studies/ILLUSTRATIVE_CASES_2026-05-30/`](../studies/ILLUSTRATIVE_CASES_2026-05-30/ILLUSTRATIVE_CASES_REPORT.md) — N=7 über die volle Skala (0,085–0,94): Großer Sprung 1958 (0,085, Katastrophe) · PKW-Maut (0,19, J-Veto, EuGH) · Open-House-Maskenverfahren 2020 (0,35, instabil — hohes J=0,80 rettet die gebrochene Ausführung S/E/C nicht) · ASFINAG (0,84) · Apollo (0,92) · Währungsreform 1948 (0,94). SEC-J trennt **monoton und konkordant** zum dokumentierten Ausgang (= *strukturelle* Übereinstimmung, **nicht** prädiktive Validität). Zusätzlich **Failure-Mode-Lokalisierung**: die gebrochene Achse sagt die Art des Scheiterns vorher (PKW-Maut bricht auf J → Veto → juristische Kassation; Open-House auf S/E/C → operativer Kollaps, kein Veto). **Offen benannt:** nicht verblindet, Single-Rater, N=7 (nicht powered), retrospektive Anwendung, framework-neutrale Fälle ≠ Climate-Lever-Feldtest. Ein **powered, verblindeter, prä-registrierter** Test (Roadmap im Report §7) bleibt die härtere nächste Stufe.

14. **Einordnung in MCDA / IAM / RDM (Entwurf vorhanden).** Die tabellarische Abgrenzung gegenüber AHP/ELECTRE/PROMETHEE, Integrated Assessment Models (DICE/FUND/PAGE) und Robust Decision Making (Lempert et al.) liegt jetzt als Reviewer-Supplement vor: [`canon/METHOD_POSITIONING.md`](METHOD_POSITIONING.md) (formalisiert Manuskript §6.2, ohne Neuheits-Alleinanspruch). **Offen bleiben** der AHP/SMART-Abgleich und die Variation der S/E/C/J-Scores (beides unter #12; die Gewichts-Sensitivität selbst liegt vor) sowie die englische Fassung für eine künftige Einreichung.

15. **Auswahlbegründung der Hebel (Entwurf vorhanden).** Die Aufnahme- und Ausschluss-Kriterien (warum diese 50; was bewusst zurückgestellt ist — Kernkraft, BECCS/DAC, großskaliges Geoengineering — und nach welchem Kriterium) sind jetzt dokumentiert: [`canon/LEVER_SELECTION.md`](LEVER_SELECTION.md). **Offen bleibt** das systematische PS-U-Scoring der ausgeschlossenen Optionen und eine vollständige *deduktive* Herleitung der Menge (bis dahin: historisch konsolidiert + Kriterien-Filter, challenge-bar).

16. **Double-Counting-Audit & Inter-Domain-Korrektur (teilweise offen).** **Update 2026-12-21 (Wald):** Ein Hebel für den Stopp der Entwaldung fehlte. D20 Entwaldungsstopp (−2,897 Gt) ist neu, D16 ist aus Griscom et al. 2017 hergeleitet (−5,0 → −3,762 Gt; SI Tab. S4, kosteneffizient, 2030; [`decisions/DEC_2026-12-21_entwaldungsstopp_d16.md`](decisions/DEC_2026-12-21_entwaldungsstopp_d16.md)). Moorschutz, Waldbewirtschaftung, Feuer und Grünland bleiben Lücken. **Update 2026-12-21:** B07 Kreislauf von −23 auf −3,7 Gt (Materialteil nach Ellen MacArthur Foundation 2019), Domäne B −14,6 → −9,8 (B09 indirekt, B10 = Deponie-Methan in der CH₄-Schicht). J01 Gebäude, I34 und C-2026-008 Präzisionsfermentation sind nicht belegt (`?`, nicht addiert). Die weiche Vermeidung (−28,5) ist gestrichen; in Schicht 2/3 des Netto-Modells sind Doppelzählungen und Geld-in-CO₂-Umrechnungen entfernt (`decisions/DEC_2026-12-21_co2_posten_vorschlag.md`). Weiter ungeprüft: B08, B11, B12, B13, C11–C14, D15, I33. **Update 2026-12-20:** Die Domänen A und E bis H (−13,2 Gt) wirken über andere, schon gezählte Hebel. Sie bleiben ausgewiesen, werden aber nicht mehr addiert (`decisions/DEC_2026-12-20_d17_enabler_co2_vorschlag.md`). **D17 Hanf** ist von −2,8 auf −0,12 Gt berichtigt (50 Mio. ha × 2,46 t CO₂/ha netto), vorläufig. Der Volltext von [Deng et al. 2026](https://doi.org/10.1016/j.indcrop.2026.124623) ist seit 2026-12-21 geprüft: 2,46 t ist dort der einzige verfügbare Netto-Wert und stammt aus einer Einzelstudie ([Pervaiz und Sain 2003](https://doi.org/10.1016/S0921-3449(02)00173-8)). Das erklärt den großen Abstand zu den Bruttowerten (9 bis 24,75 t): Beide kommen nicht aus derselben Rechnung. Offen: Die Einzelstudie selbst ist nicht gelesen. Per-Domain-Overlap ist seit 2026-12-21 für B nachvollziehbar (B07 schließt B10 ein; die frühere Angabe „B07 schluckt B08–B12: −32 → ~−16 Gt“ war nie gerechnet), und der realistische Netto-Median (−16,7 Gt, Monte-Carlo) ist dokumentiert. Offen bleiben: ~~eine **Sankey-Visualisierung** der Carbon-Flows~~ (✅ [`studies/CARBON_FLOW_2026-05-30/`](../studies/CARBON_FLOW_2026-05-30/README.md): Brutto −30,88 → Netto-Median −16,7, Overlaps bereinigt), ~~eine **Hebel-zu-Hebel-Konflikt-Matrix**~~ (✅ **Erst-Entwurf**: [`studies/CONSISTENCY_MATRIX_2026-05-30/`](../studies/CONSISTENCY_MATRIX_2026-05-30/CONSISTENCY_MATRIX_REPORT.md) — 44×44, 121 dokumentierte Kanten, materialisiert die ⊥-Relation auditierbar; nur B12 mit niedrigem C\*=0,50 = der Warnschwellen-Hebel. Systematische Konflikt-Elicitation noch offen), die **Inter-Domain-Rückkopplung** (dekarbonisiert die C-Domäne den Strom, ändert sich die B-Domänen-Materialvorkette — bisher nicht modelliert) die **YAML-Domain-Tag-Zuordnung** ist ✅ bereinigt (Tag-Renames in `co2_master.yaml` v1.3; Doku-Nachzug 2026-05-30, total-neutral — einziger Rest: F23/F24-Wert-Ownership, ebenfalls total-neutral). *(Update 2026-10-14: Die Overlap-Bereinigung ist jetzt maschinenlesbar in [`canon/data/overlap_matrix.yaml`](data/overlap_matrix.yaml) — Gruppen-Ebene für B/C/D (Paar-Koeffizienten nur wo belegt: D15↔D16) plus Zuordnung CO₂eq-Schicht ↔ CH₄/N₂O-Schicht für den all-GHG-Punktwert −44,73; automatisch geprüft (CI-Check 11). Paar-Koeffizienten für B07↔B08–B12 und C11↔C12–C14 bleiben ungedeckt durch Quellen und sind als `not_sourced` markiert.)* Lesart bis dahin: **−16,7 Gt = realistischer Netto-Wert, −30,88 Gt = gescreentes Potenzial-Ceiling** (beide in STATUS.md §2 getrennt geführt) — bei der Kommunikation gleichrangig nennen, nicht das Ceiling allein.

17. **Natur-Tor: erst auf fünf Hebel angewandt (teilweise offen).** Seit 2026-12-18 gilt neben dem J-Veto ein eigenes Natur-Veto ([`DEC_2026-12-18_natur_tor`](decisions/DEC_2026-12-18_natur_tor.md)). Eine KI-Ersteinschätzung liegt für C11, C12, D19 und K03 vor ([`NATUR_TOR_2026-12-19`](../studies/NATUR_TOR_2026-12-19/REPORT.md)); B12 ist nicht bestimmbar, weil die Herkunft der Biomasse fehlt. 44 Hebel sind **noch nicht** geprüft, ein Veto bei einzelnen Hebeln ist möglich. Die Skalen und die Schwelle 0,50 sind normative Setzungen. Leidensfähigkeit und Eigenwert sind nach Evidenz gestufte Annahmen, keine Messwerte.

18. **D19 und K03: CO₂-Werte auf die Flächenrechnung korrigiert (2026-12-19, teilweise offen).** Beide Werte standen ohne Herleitung im YAML und passten nicht zu Fläche und Ertrag in Band 4: D19 −0,3 → −0,0003 Gt, K03 −0,20 → −0,01 Gt ([`DEC_2026-12-19_d19_k03_flaechenrechnung`](decisions/DEC_2026-12-19_d19_k03_flaechenrechnung.md)). Offen bleibt: (a) Eiweiß- und Biodiesel-Mengen von D19 passen weiter nicht zu 5.000 ha; (b) S ist seit 2026-12-20 neu bewertet: D19 0,00, K03 nicht belegt; (c) K01, K02 und K04 sind seit 2026-12-20 hergeleitet (−0,75 → −0,60, −0,35 → −0,26, −0,20 → −0,08 Gt; [`DEC_2026-12-20_k01_k02_k04_herleitung`](decisions/DEC_2026-12-20_k01_k02_k04_herleitung.md)), aber auf nur einer Quelle (Griscom et al. 2017). Mehr als die Hälfte der Wiederherstellungs-Wirkung ist vermiedener Abbau alter Sedimentspeicher unter der Annahme, dass noch 50 % davon da sind; er endet nach etwa 20 Jahren. Ohne ihn wären es zusammen rund 0,57 statt 0,94 Gt. Der Schutz-Wert für Mangroven beruht auf 0,7 % Verlust pro Jahr; neuere Flächendaten zeigen netto rund 0,14 %.

19. **S, E und C: bei 42 von 43 Hebeln nicht vollständig belegt (2026-12-20, offen).** Die E-Werte bis impact v2.14 waren gesetzt, nicht berechnet, und der Kanon enthielt mehrere verschiedene E-Definitionen. Seit der E-Methode ([`DEC_2026-12-19_E_methode`](decisions/DEC_2026-12-19_E_methode.md)) zählt E nur noch als Experten-Urteil auf fester Skala mit Beleg. Das tragen bisher C11, D16, K01, K02 und K04. Seit 2026-12-20 gilt dasselbe für S und C ([`DEC_2026-12-20_s_c_belege_pruefung`](decisions/DEC_2026-12-20_s_c_belege_pruefung.md)): S ist bei 5, C bei 12 Hebeln belegt. Alle drei Werte hat nur C11 (SEC-J 0,69). Es gibt keinen Durchschnitt mehr. Offen: (a) vergleichende Kostenbelege für die 38 Hebel; (b) alle Werte sind Selbstbewertung mit KI-Unterstützung und nicht unabhängig geprüft; (c) bei den meisten Hebeln fehlt eine belegte Problemgröße, ohne die S nicht bestimmbar ist; (d) bei K01, K02 und K04 fehlen Küstenschutz und Fischerei im Vergleich.

20. **KI-Blind-Review des Manuskripts v0.2 (2026-12-21, offen).** Ein anonymisierter Lesedurchgang ([`Gutachten3_Blind_v0.2_2026-12-21`](../manuscript/peer_reviews/Gutachten3_Blind_v0.2_2026-12-21.md); KI-Selbstprüfung, kein unabhängiges Review) empfiehlt „reject in der vorliegenden Form“. Die faktischen Fehler sind behoben ([`CORRIGENDUM_2026-12-21`](en/CORRIGENDUM_2026-12-21.md)). Offen bleiben: (a) Die Definition nennt S, E und C notwendige Bedingungen, der Score ist aber eine ausgleichende Summe: S = 0 mit E = C = J = 1 ergibt 0,70. Nur J hat ein Veto. (b) Die Abzugsregel für Überlappungen und die Monte-Carlo-Simulation stehen nicht im Manuskript, nur im Repo (#16). (c) Das CO₂-Potenzial wird auf eine CO₂eq-Baseline bezogen; ein Zieljahr fehlt. (d) Einzelne J-Werte gibt es für 23 von 50 Hebeln, für A und E bis H nur Domänen-Mittel; „kein J-Veto“ gilt für die bewerteten. (e) B07 setzt mit −23 Gt die adressierbaren Emissionen (45 % von rund 51 Gt) als Potenzial; die zitierte Quelle nennt in ihrer Kurzfassung für fünf Bereiche (Zement, Aluminium, Stahl, Kunststoffe, Ernährung) 9,3 Gt CO₂e im Jahr 2050 (nachgeschlagen 2026-12-21, Volltext nicht gelesen). (f) Die Replikationstoleranz ±0,05 ist kleiner als eine Skalenstufe (0,0625 bei E, 0,075 bei S und C). (g) Die Falsifikationskriterien sind nicht prüfbar, solange W_min nicht beziffert ist. (h) Die Gewichts-Sensitivität (#12) beschreibt den Stand vor der Neubewertung; für C11 wechselt die Klasse schon bei einer Gewichtsverschiebung von 0,05.

---

## Wie mit neuen Kritiken umgehen

Neue, hier nicht gelistete Einwände sind **willkommen** — als Issue, Fork oder Korrespondenz. Berechtigte Punkte werden eingeräumt und verortet (Spurensuche: prüfen, was stimmt, ändern); methodisch-belegte Aussagen werden präzisiert, aber nicht für ein breites Publikum weichgespült, wenn das gute Strukturen zerstören würde. Maßstab ist *unbelegt vs. methodisch-belegt*, nicht *klingt-stark*.

*Companion-Dokumente: [`canon/STATUS.md`](STATUS.md) (Werte/Methode/Status), `_tools/spec_consistency_audit.py` (Drift-Kontrolle).*
