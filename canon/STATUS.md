# Provolution — Autoritativer Status & Werte-Glossar

**Stand:** 2026-12-22 (neuer Hebel I41 Elektroautos −0,40, −27,84 → −28,24; davor B08 und B13 nicht belegt, I33 −1,0 → −0,6, −30,04 → −27,84; davor F-Gas-Schicht −0,7 → −1,2, alle Treibhausgase netto −20,2 → −20,5, CO₂ unverändert; davor Methan-Schicht −7,38 → −4,28, alle Treibhausgase netto −22,7 → −20,2, CO₂ unverändert; davor Lachgas-Schicht −5,77 → −0,49, alle Treibhausgase netto −26,7 → −22,7, CO₂ unverändert; davor B12 Biomasse nicht belegt, −32,54 → −30,04; davor Boden-und-Arten-Profil eingeführt, MSA-Werte ohne Quelle zurückgezogen, keine CO₂-Änderung; davor fünf belegte Hebel neu: C15, D14, D22, I39, I40, −30,30 → −32,54; Prognosen für unbelegte Hebel getrennt in `zu_pruefen.yaml`; davor Moorschutz und Wiedervernässung D21 neu, Moor-Wiederherstellung aus D16 verschoben, −29,62 → −30,30; davor Strom-Deckel C11 −15,0 → −11,04, −30,88 → −29,62; davor J-Werte quellengeprüft: 11 von 25 belegt, 14 `?`, C11 SEC-J 0,69 → 0,64; davor Entwaldungsstopp D20 neu und D16 aus Griscom 2017 hergeleitet, −29,22 → −30,88; davor weitere CO₂-Posten: B07 −3,7 nach EMF 2019, J01/I34/C-2026-008 nicht belegt, weiche Vermeidung gestrichen, Schicht 2/3 bereinigt; davor nach Release v2.4: Querschnitts-Auflage Just Transition; S, E und C nur mit Beleg, SEC-J nur für C11 berechenbar; Natur-Tor als eigenes Veto; indirekte Domänen A, E bis H nicht mehr addiert; D17 Hanf vorläufig −0,12; D19/K03-Flächenrechnung; Werte-YAMLs co2 v1.17 / impact v2.29) · **Charakter:** eingefrorener Status-Snapshot (living document)
**Zweck:** Eine einzige autoritative Quelle dafür, *welche* Methode, *welche* Kennzahlen und *welche* Dokumente aktuell gültig sind — und welche historisch/überholt sind.

> **Note for external readers (EN):** This file is the single authoritative status snapshot. Headline totals appearing elsewhere in this repository may be historical. Whenever a number conflicts, **this file and the CANON data files (`canon/data/*.yaml`) take precedence.** All mitigation totals are *screened technical/systemic potential under stated assumptions* — **not forecasts** and **not immediately realizable annual reductions.**

---

## 1. Methoden-Status

| Aspekt | Autoritativer Stand | Quelle |
|---|---|---|
| Methoden-Version | **PS-U 2.0 / SEC-J** (autoritativ seit 2026-05-10) | `canon/de/06_framework_extensions_v2.0_SECJ.md` |
| Formel STANDARD | `SEC-J = 0.30·S + 0.25·E + 0.30·C + 0.15·J` | impact_master.yaml `sec_j_scores.meta.formula_standard` |
| S-, E- und C-Werte (E seit 2026-12-19, S und C seit 2026-12-20) | Experten-Urteile auf fester Skala (0,00 / 0,25 / 0,50 / 0,75 / 1,00), E gegen realistische Alternativen, nur mit Beleg, sonst `?`. Die früheren Formeln für S, E und C sind historisch | `canon/decisions/DEC_2026-12-19_E_methode.md` · `canon/decisions/DEC_2026-12-20_s_c_belege_pruefung.md` · Skala: `studies/SECJ_INDEPENDENT_TEST_2026-10-14/RUBRIC.md` |
| Formel JUSTICE | `SEC-J = 0.25·S + 0.15·E + 0.20·C + 0.40·J` (J-fokussierte Audits, z.B. E21) | impact_master.yaml `formula_justice` |
| J-Veto | `SEC-J = null`, wenn `J < 0.50` | s.o. `veto_threshold` |
| J-Flag „soziale Inkonsistenz" | `J < 0.40` | `flag_soziale_inkonsistenz_threshold` |
| J-Warnschwelle | `J < 0.80` (kein Veto, dokumentierte Implementierungs-Auflage) | `warning_threshold` |
| Natur-Tor (seit 2026-12-18) | eigenes Veto neben J: Bleibt `J_Natur > 0.50` nach der Veto-Kaskade, ist die Maßnahme nicht zulässig. J und SEC-J bleiben unverändert | `canon/de/06_framework_extensions_v2.0_SECJ.md` §12 · `canon/decisions/DEC_2026-12-18_natur_tor.md` |
| Boden-und-Arten-Profil (seit 2026-12-22) | vier Felder (Schadstoff, Giftwirkung, Bodenleben, Arten), nur mit Beleg, mit nichts verrechnet | `canon/de/06_framework_extensions_v2.0_SECJ.md` §13 · `canon/decisions/DEC_2026-12-22_boden_arten_profil.md` |
| Belegregel für J (entschieden und umgesetzt 2026-12-21) | J zählt wie S, E und C nur mit Beleg, sonst `?`. `?` heißt „Veto ungeprüft“: kein Veto, kein Ausschluss, kein SEC-J | `canon/decisions/DEC_2026-12-21_belegregel_j.md` · `canon/decisions/DEC_2026-12-21_j_belege_pruefung.md` |
| **DEPRECATED** | SECJ_SPEC v1.0 (alte Formel `0.40·S + 0.25·E + 0.15·C + 0.20·J`) | `canon/de/SECJ_SPEC_v1.0.md` (Deprecation-Header) |

Pre-v1.0-Manuskript-Formel (`0.5·S + 0.3·E + 0.1·C + 0.1·J`) ist ebenfalls überholt — siehe Corrigenda `canon/en/CORRIGENDUM_2026-04-27.md` + `CORRIGENDUM_2026-05-28.md` (Formel). Außerdem nutzt das Manuskript v0.1 in §3.1 und Limitation 5 noch die 3-Achsen-Formel `SEC = 0.5·S + 0.3·E + 0.2·C` (ohne J, Vor-SEC-J); sie ist durch SEC-J STANDARD (Zeile oben) ersetzt, der eingefrorene Snapshot bleibt unverändert (ergänzt 2026-12-12). Zahlen/Struktur-Drift des Submitted-Snapshots (n 40→49, 10→11 Domänen, SEC 0.914→SEC-J Ø 0.90, −58.0→−58.6) ist dokumentiert in `canon/en/CORRIGENDUM_2026-05-30.md`; die D18-Drift-Resolution (−58.6→−57.05, Netto −43.2→−42.2) in `canon/en/CORRIGENDUM_2026-10-14.md`; die D19/K03-Flächenrechnung (−57.05→−56.56, Netto −42.2→−41.9) in `canon/en/CORRIGENDUM_2026-12-19.md`; die Herleitung von K01/K02/K04 (−56.56→−56.20, Netto −41.9→−41.6) in `canon/en/CORRIGENDUM_2026-12-20.md`; die E-Werte und Durchschnitte (Ø 0.90 → nicht berechenbar) in `canon/en/CORRIGENDUM_2026-12-20_E_SCORES.md`.

**Entscheidung 2026-05-29 (User):** PS-U 2.0 STANDARD ist die kanonische Provolution-Gewichtung. Band 5 (`canon/de/05_Band5_*`, v3.1) trug noch die v1.0-Gewichte und wurde mit PR #18 auf STANDARD reconciled (Formel, Berechnungsbeispiele, Priorisierungs-Matrix; Legacy-3-Achsen-Tabellen als solche markiert). **J wirkt primär über das Veto (J<0,50), nicht über sein Komposit-Gewicht (0,15)** — geringes Gewicht ≠ Abwertung.

**J-Veto-Geltung (Klarstellung 2026-05-30, User):** Im **operativen Betrieb** gilt der J<0,50-Veto **universell** (beide Modi) — das ist die Provolution-**Anwendungsregel** (Band 1 `J_min = 0,50` + Antifragilitäts-Prinzip), gelegt über die generische PS-U-Engine. Die Engine-Defaults in `06_framework_extensions_v2.0_SECJ.md` §3 (STANDARD: nur weiche J<0,40-Flag) und §4 (JUSTICE: J<0,50-Hard-Stop) beschreiben die **Engine-Ebene**; die operative Provolution-Regel ist strenger und veto-t bei J<0,50 **immer**. Ein **Entwicklungs-/Debug-Modus** kann die Prüfung trotz Veto fortlaufen lassen (Inspektion/Entwicklung), erzeugt aber **nie** kanonische/operative Verdikte. Damit ist die scheinbare STANDARD-vs-JUSTICE-Spannung aufgelöst: Engine-Default ≠ operative Anwendungsregel.

---

## 2. Werte-Glossar (Headline-Totale)

Das Repository führt **mehrere verschiedene Totale**, weil sie **verschiedene Metriken** messen. Sie sind kein Widerspruch — aber nur die als CURRENT markierten gelten. Domain-Level-Werte stehen ausschließlich in den YAML-SSoT-Dateien (diese Datei kopiert sie bewusst nicht, um keine Drift zu erzeugen).

| Wert | Bedeutung | Status | Quelle |
|---:|---|---|---|
| **−28,24 Gt/a** | CO₂-Schicht 1 (direkt, „reduktion_hart“), gescreentes Brutto-Potenzial vor Rebound | ✅ **CURRENT** (v1.19, 2026-12-22: neuer Hebel I41 Elektroautos −0,40 (IPCC, ohne Überschneidung mit I39 und I33). v1.18, 2026-12-22: B08 −1,5 und B13 −0,3 nicht belegt, I33 −1,0 → −0,6 (IPCC). v1.17, 2026-12-22: B12 Biomasse −2,5 nicht belegt, nicht addiert. v1.16, 2026-12-22: C15 Gebäudebetrieb −0,70, I39 Umstieg ÖPNV und Rad −0,70, I40 Effizienz Lkw und Bus −0,40 (IPCC AR6 WGIII Kap. 12), D14 Agroforst −0,439 (Griscom et al. 2017), D22 Ernährungswandel 0,0. v1.15, 2026-12-21: neuer Hebel D21 Moorschutz und Wiedervernässung −1,072 (Griscom et al. 2017: Moorschutz 0,678 + Moor-Wiederherstellung 0,394 aus D16), D16 −3,762 → −3,368. v1.14, 2026-12-21: C11 Erneuerbare −15,0 → −11,04 = 80 % × 13,8 Gt Strom-CO₂ (IEA Electricity 2025), vorher über dem ganzen Stromsektor. v1.13: D16 −5,0 → −3,762 und neuer Hebel D20 Entwaldungsstopp −2,897, beide aus Griscom et al. 2017. v1.12: B07 −23 → −3,7, Domäne B −14,6 → −9,8; J01, I34 und C-2026-008 nicht belegt, nicht addiert. v1.11: indirekte Domänen A, E bis H mit −13,2 Gt ausgewiesen, nicht addiert) | `canon/data/co2_master.yaml` v1.17 `gesamt.reduktion_hart` · `canon/decisions/DEC_2026-12-22_b12_biomasse.md` · `canon/decisions/DEC_2026-12-22_belegte_hebel_aufnahme.md` · `canon/decisions/DEC_2026-12-21_c11_strom_deckel.md` · `canon/decisions/DEC_2026-12-21_co2_posten_vorschlag.md` |
| **−28,24 Gt/a** | CO₂-Gesamtpotenzial = Schicht 1; die „weiche Vermeidung“ (−28,5) ist seit 2026-12-21 gestrichen, weil sie seit Januar 2026 ohne Herleitung stand | ✅ **CURRENT** | co2_master.yaml `gesamt.total_potenzial` |
| **0,489 (48,9 %)** | Anteil von Schicht 1 an der globalen Baseline (57,7 Gt CO₂eq, 2024, UNEP EGR 2025). Potenzial, keine Prognose. Baseline seit 2026-12-12 (`DEC_2026-12-12_baseline_global_emissions`) | ✅ **CURRENT** | co2_master.yaml `gesamt.anteil_global_emissions` |
| **−15,0 Gt/a** | Realistischer **CO₂-Netto-Erwartungswert** (Monte-Carlo Szenario B, Median) [90 %-KI −19,1…−11,2]; 26,0 % der Baseline (ohne I41: −14,7; vor B08/B13/I33: −16,1; mit B12: −17,7; bis 2026-12-22: −16,3; vor D21 am 2026-12-21: −15,9; vor dem Strom-Deckel C11: −16,7; davor ohne D20: −15,6). Schicht 2 seit 2026-12-21 nur noch −0,5/−0,9/−1,25, Schicht 3 = 0 | ✅ **CURRENT** (realistische Lesart) | `studies/CO2_BILANZ_2026-05-28/monte_carlo.py` |
| **−2,0 Gt/a** | CO₂-Netto bei **50 %-Umsetzungs-Stresstest** (Szenario S, Median −2,00) [−4,7…+0,4] | ✅ **CURRENT** (konservativ) | ebd. |
| **−34,21 Gt CO₂eq/a** | **all-GHG** (CO₂+CH₄+N₂O+F-Gase, GWP100 AR6), Brutto-Potenzial; seit 2026-12-21 ohne Overlap (B10-Deponie-Methan steht nur noch in der CH₄-Schicht). N₂O-Schicht am 2026-12-22 korrigiert (−5,77 → −0,49, `canon/decisions/DEC_2026-12-22_lachgas_schicht.md`). CH₄-Schicht am 2026-12-22 korrigiert (−7,38 → −4,28, `canon/decisions/DEC_2026-12-22_methan_schicht.md`). F-Gas-Schicht am 2026-12-22 belegt (−0,7 → −1,2, `canon/decisions/DEC_2026-12-22_f_gas_schicht.md`). Grenzfälle: −28,24 (volle) … −34,21 (keine Überlappung) | ✅ **CURRENT** | `canon/data/impact_master.yaml` `ghg_total` · `canon/data/overlap_matrix.yaml` |
| **−19,3 Gt CO₂eq/a** | **all-GHG netto** (nach Umsetzung, Verlusten, Rebound) — Monte-Carlo Szenario B, Median [90 %-KI −23,6…−15,5]; ≈ 33,5 % der 57,7-Gt-Baseline (die Baseline ist all-GHG → passender Vergleich) | ✅ **CURRENT** | `studies/CO2_BILANZ_2026-05-28/ghg_monte_carlo.py` · `canon/decisions/DEC_2026-10-14_ghg_monte_carlo.md` |
| **−0,5 bis −3,0 Gt/a** | **Zu prüfen (Prognose):** Dreizehn Hebel ohne ausreichenden Beleg, zehn davon mit Potenzialrechnung. **Zählt in keiner Summe mit** und ist keine Headline | ⏳ **PROGNOSE** | `canon/data/zu_pruefen.yaml` · `canon/decisions/DEC_2026-12-22_belegte_hebel_aufnahme.md` |
| ~~−30,30 / 0,525 / −16,3 / −2,72 / −44,15 / −26,9~~ | Werte ohne C15, D14, D22, I39, I40 | ❌ **SUPERSEDED** 2026-12-22 (Zwischenstand, kein Release) | `canon/decisions/DEC_2026-12-22_belegte_hebel_aufnahme.md` |
| ~~−29,62 / 0,513 / −15,9 / −2,49 / −43,47 / −26,4~~ | Werte mit Moor-Wiederherstellung in D16 (−3,762) und ohne Moorschutz | ❌ **SUPERSEDED** 2026-12-21 (Zwischenstand, kein Release) | `canon/decisions/DEC_2026-12-21_moorschutz_d21.md` |
| ~~−29,22 / 0,506 / −15,6 / −2,35 / −43,07 / −26,2~~ | Werte mit D16 −5,0 ohne Herleitung und ohne Entwaldungsstopp | ❌ **SUPERSEDED** 2026-12-21 (Zwischenstand, kein Release) | `canon/decisions/DEC_2026-12-21_entwaldungsstopp_d16.md` |
| ~~−40,32 / −68,82 / 0,699 / −31,6 / −8,5 / −52,17 / −40,6~~ | Werte mit B07 −23 (Domäne B −14,6), J01 −3,0, I34 −0,3, C-2026-008 −3,0, weicher Vermeidung −28,5 und der alten Schicht 2/3 (−6,0 / −7,6) | ❌ **SUPERSEDED** 2026-12-21 (Zwischenstand 2026-12-20, kein Release) | `canon/decisions/DEC_2026-12-21_co2_posten_vorschlag.md` · `canon/en/CORRIGENDUM_2026-12-21_FURTHER_CO2_ITEMS.md` |
| ~~−58,6 / −87,1 / 1,065 / −43,2 / −14,9~~ | Werte vor der D18-Drift-Resolution (D18 trug −1,6 ohne Herleitung; Band 4: Urbane Landwirtschaft −0,05) | ❌ **SUPERSEDED** 2026-10-14 (Release v2.2 und älter) | `canon/decisions/DEC_2026-10-14_d18_band4_canonical.md` · `canon/en/CORRIGENDUM_2026-10-14.md` |
| ~~−56,20 / −84,70 / 0,974 / −41,6 / −14,0 / −68,05 / −50,7~~ | Werte, solange die indirekten Domänen A, E, F, G und H (−13,2 Gt) mitaddiert wurden und D17 Hanf mit −2,8 Gt geführt war | ❌ **SUPERSEDED** 2026-12-20 (Zwischenstand, kein Release) | `canon/decisions/DEC_2026-12-20_d17_enabler_co2_vorschlag.md` · `canon/en/CORRIGENDUM_2026-12-20_INDIRECT_DOMAINS.md` |
| ~~−56,56 / −85,06 / 0,980 / −41,9 / −14,2 / −68,41 / −50,9~~ | Werte vor der Herleitung von K01, K02 und K04 (STUB-Mittelwerte −0,75 / −0,35 / −0,20) | ❌ **SUPERSEDED** 2026-12-20 (Zwischenstand 2026-12-19, kein Release) | `canon/decisions/DEC_2026-12-20_k01_k02_k04_herleitung.md` · `canon/en/CORRIGENDUM_2026-12-20.md` |
| ~~−57,05 / −85,55 / 0,989 / −42,2 / −14,3 / −68,90 / −51,2~~ | Werte vor der D19/K03-Flächenrechnung (D19 trug −0,3 und K03 −0,20 ohne Herleitung; Band 4 ergibt −0,0003 und −0,01) | ❌ **SUPERSEDED** 2026-12-19 (Release v2.4 und älter) | `canon/decisions/DEC_2026-12-19_d19_k03_flaechenrechnung.md` · `canon/en/CORRIGENDUM_2026-12-19.md` |
| ~~−68,85 / −51,6~~ | all-GHG-Werte vor der D18-Drift-Resolution | ❌ **SUPERSEDED** 2026-10-14 | ebd. |
| ~~−64,5 Gt/a~~ | Früher als „all-GHG, Overlap-bereinigt“ geführt | ❌ **DEPRECATED** 2026-10-14 — war nie bereinigt, sondern die naive Summe auf CO₂-Basis v2.0 (−50,7−7,5−5,6−0,7) | `canon/decisions/DEC_2026-10-14_ghg_total_range.md` |
| ~~−50,7 Gt/a~~ | Älterer „100 % von Ziel“-Snapshot | ❌ **DEPRECATED-SNAPSHOT** | historische Stände in `canon/de/05_Band5_*`, `canon/docs/BAND5_INTEGRATION_H01.md` |
| ~~−58,0 Gt/a~~ | Vor-Drift-Resolution-Wert (B09/B10, 2026-05-28) | ❌ **SUPERSEDED** | alte README/GitHub-Description-Stände |
| ~~−32,3 Gt/a~~ | „Rebound-adjustiert“ (Pauschal-Rebound 50 % auf das nie bereinigte −64,5) | ❌ **DEPRECATED** 2026-10-14 — Rebound nur noch in Monte-Carlo | `canon/decisions/DEC_2026-10-14_rebound_single_source.md` |

**Defensive Lesart aller Potenzial-Werte:** Es sind *gescreente technisch/systemische Potenziale unter definierten Annahmen* — keine Prognosen, keine sofort realisierbaren Jahres-Reduktionen. Sie enthalten Overlaps, Constraints und Unsicherheitsbänder. Die realistischen Netto-Größen sind die Monte-Carlo-Mediane (CO₂: −14,7 Szenario B / −1,9 Stresstest S; all-GHG: −19,1 Szenario B).

---

## 3. Hebel- & Domänen-Zählung

| Größe | Wert | Anmerkung |
|---|---:|---|
| Domänen | **11 (A–K)** | inkl. J Konstruktion + K Marine & Küste (v1.5 2026-05-29) |
| Hebel im Kanon gesamt | **57** | inkl. Communities, STUB, yaml-only; seit 2026-12-22 mit I41 Elektroautos, C15 Gebäudebetrieb, D14 Agroforst, D22 Ernährungswandel, I39 Umstieg ÖPNV und Rad, I40 Effizienz Lkw und Bus; seit 2026-12-21 mit D20 Entwaldungsstopp und D21 Moorschutz und Wiedervernässung (beide yaml-only) |
| band4-canonical | **38** | Vollkonzept in Band 4 v4.2 |
| STUB | **1** | nur I34 (Kreislauf-LNF) |
| CO₂-Wert nicht belegt (`?`, nicht addiert) | **6** | J01, I34, C-2026-008, B12, B08, B13 (seit 2026-12-21, `canon/decisions/DEC_2026-12-21_co2_posten_vorschlag.md`; B12 seit 2026-12-22, `canon/decisions/DEC_2026-12-22_b12_biomasse.md`; B08 und B13 seit 2026-12-22, `canon/decisions/DEC_2026-12-22_b08_b13_i33.md`); dazu ohne CO₂-Wert: E22, F24–F26 und vier Community-Einträge |
| Gesamt-Ø SEC-J | **nicht berechenbar** | S, E oder C fehlt bei 42 von 43 Hebeln, damit entfallen auch alle Domain-Ø. Bis 2026-12-19: 0,90. `canon/decisions/DEC_2026-12-20_s_c_belege_pruefung.md` |
| Hebel mit berechenbarem SEC-J | **1** | C11 0,64 (J 0,85 → 0,50 seit 2026-12-21; davor 0,69, bis 2026-12-20: 0,88). D16, K01, K02 und K04 hatten bis dahin 0,85 / 0,83 / 0,70 / 0,69; ihr S ist nicht belegt, bei K02 auch C. K02 und K04 tragen mit E = 0,00 weiter den Flag INEFFIZIENT (E < 0,40), nur auf das Ziel CO₂ bezogen |
| Belegte Einzelwerte | **S 5 · E 5 · C 12** von 43 | S: C11, C12, D19, H32, I35 · E: C11, D16, K01, K02, K04 · C: B08, B11, B13, C11, C12, D16, D18, D19, H30, J01, K01, K04. `?` heißt „nicht belegt“, nicht „schlecht“. Dazu F22, G28, G29 ohne je vergebene Werte; die fünf Community-Einträge stehen auf `?` |
| Belegte J-Werte | **11 von 25** | 0,50: B07, B10, C11, C12, C13, C14, D15, D16, D18, K01 · 0,75: I35. Übrige 14 `?`. Domänen-Mittel für J (A, E bis H) entfallen. `canon/decisions/DEC_2026-12-21_j_belege_pruefung.md` |
| J-Veto-Auslösungen | **0 von 11 geprüften** | Veto bei 14 Hebeln ungeprüft (`J = ?`). Hinweis B12: Die Quelle zu Biokraftstoffen deutet auf höchstens 0,50, bei großer Menge auf ein Veto |
| Natur-Tor, geprüfte Hebel | **4 von 57** | KI-Ersteinschätzung 2026-12-19: C11, C12, K03 bestanden mit Auflage, D19 nicht berührt. B12 nicht bestimmbar (Herkunft der Biomasse fehlt). Für die übrigen 52 keine Aussage. `studies/NATUR_TOR_2026-12-19/REPORT.md` |
| Boden-und-Arten-Profil, geprüfte Pflicht-Hebel | **4 von 10** (teilweise) | D14: Arten +. D17: Arten ± (vorläufig, nur Bestäuber, mit Auflage). D15: Schadstoff ±, Bodenleben +, Arten + (vorläufig). D21: Schadstoff − (vorläufig, Quecksilber im Wasser, mit Auflage), Bodenleben ±, Arten ±. Übrige Felder ?. B12, D16, D18 bis D20 und D22 nicht geprüft. `canon/data/boden_arten_profil.yaml` · `studies/BODEN_ARTEN_PROFIL_2026-12-22/` |
| J-Warnschwellen (`J < 0.80`) | **11** | alle elf belegten J-Werte (zehnmal 0,50, I35 0,75). Die Schwelle liegt über dem Anker 0,50 „gemischt“; ob sie bleibt, ist offen. Bis 2026-12-21: 3 (B09, B11, B12, jetzt `?`) |
| Querschnitts-Auflage Just Transition | **1** | gilt für alle Hebel mit Arbeitsplatzabbau in einem Sektor, unabhängig vom J-Wert; keine Score-Wirkung. Band 4 E21 Sektion 9 · `canon/decisions/DEC_2026-12-18_just_transition_querschnitt.md` |

> ⚠️ Veraltete Zählungen, die noch im Umlauf sind: **„43 levers / 10 domains"** (Vor-K/J-Stand) und **„30 Anwendungen"** (sehr alt). Aktuell gilt **57 / 11 / 38 band4-canonical**.

---

## 4. Peer-Review-Status (nüchtern)

- **Charakter:** Preprint / living research repository. **Noch nicht extern peer-reviewed.**
- **Einreichungsstatus:** Earth System Governance — **abgelehnt (Desk Rejection, 2026-06-22, Ms. Ref. ESG-D-26-00069)**, vor dem Peer Review; Begründung des Journals: unklare Ziele, Methodik und Beitrag. Das Manuskript ist derzeit bei keinem Journal eingereicht. Vormaliges Ziel Nature Climate Change ist **revidiert** — siehe `manuscript/JOURNAL_SUBMISSION_PACKAGE.md`.
- **Interne Methodik-Audits (Probatio Familia, „PF"):** Selbst-administrierte Prüfläufe in separater KI-Umgebung (Gemini Gems). Das sind **strukturierte Selbst-Prüfungen, kein unabhängiges Peer Review.** Berichte: `studies/AI_AUDIT_2026-05-28/`.
- **Reliabilitäts-Studie:** ⚠️ **Artefakt nicht auffindbar** (Prüfung 2026-10-14): Der früher hier genannte Ordner `studies/RELIABILITY_2026-04-20/` (Inter-Rater + Blind-Retest, N=10) existiert weder in diesem Repo noch in der Historie von Provolution-legacy noch in den Sicherungen. Die Aussage ist daher **zurückgezogen**, bis Daten vorliegen. Vorhanden ist nur eine Divergenz-Analyse zweier Prüf-Versionen an zwei Hebeln (`studies/GEM_AUDITS_2026-04-21/`). Ein unabhängiger SEC-J-Test ist Arbeitspaket 2 der Roadmap (`canon/decisions/DEC_2026-10-14_roadmap_external_validation.md`).
- **KI-Blind-Review von v0.2 (2026-12-21):** Ein anonymisierter Lesedurchgang des konsolidierten Entwurfs, nachgerechnet gegen den Text. Das ist eine **KI-Selbstprüfung, kein unabhängiges Review.** Empfehlung: „reject in der vorliegenden Form“, weil SEC-J nur für einen Hebel berechenbar ist und die Kopfzahlen im Manuskript nicht hergeleitet werden. Faktische Fehler sind in v0.2 behoben und für v0.1 in `canon/en/CORRIGENDUM_2026-12-21.md` festgehalten; die methodischen Befunde sind offen (`canon/LIMITATIONS.md` #20). Bericht: `manuscript/peer_reviews/Gutachten3_Blind_v0.2_2026-12-21.md`.
- **Konsequenz:** Formulierungen wie „validated", „ready", „100 % gaps closed" beziehen sich auf **interne Checklisten**, nicht auf externe Begutachtung. Sie werden in den Manuskript-Paketen entsprechend nüchtern markiert (siehe §5).
- **Stärkste Einwände offen benannt + beantwortet:** [`canon/LIMITATIONS.md`](LIMITATIONS.md) (Limitations & Anticipated Critiques) — antifragiles Besitzen der Angriffsfläche statt Verstecken.

---

## 5. Dokument-Status (was gilt, was ist historisch)

| Dokument | Status |
|---|---|
| `canon/data/co2_master.yaml` v1.19 | ✅ CURRENT — CO₂-SSoT (v1.19 = I41 Elektroautos −0,40 neu, −27,84 → −28,24; v1.18 = B08, B13 nicht belegt, I33 −0,6, −30,04 → −27,84; v1.17 = B12 nicht belegt, −32,54 → −30,04; v1.16 = fünf belegte Hebel, −30,30 → −32,54; v1.15 = Moorschutz und Wiedervernässung D21, −29,62 → −30,30; v1.14 = Strom-Deckel C11, −30,88 → −29,62; v1.13 = Entwaldungsstopp D20 und D16-Herleitung, −29,22 → −30,88; v1.12 = weitere CO₂-Posten, −40,32 → −29,22; v1.7 = D18-Drift-Resolution, −58,6 → −57,05; v1.8 = Baseline 57,7 Gt; v1.9 = D19/K03-Flächenrechnung, −57,05 → −56,56; v1.10 = K01/K02/K04 hergeleitet, −56,56 → −56,20; v1.11 = indirekte Domänen nicht addiert und D17 −0,12, −56,20 → −40,32) |
| `canon/data/overlap_matrix.yaml` v1.2 | ✅ CURRENT — maschinenlesbare Doppelzählungs-Bereinigung (Hebel-Gruppen B/C/D + CO₂eq-↔-Gas-Schicht); geprüft durch Check 11. v1.2 (2026-12-21): Gruppe B neu (B07 −3,7 schließt B10 ein, B09 indirekt), Gas-Overlap B10 2,0 → 0 |
| `canon/data/impact_master.yaml` v2.31 | ✅ CURRENT — Multi-Impact-SSoT (inkl. SEC-J-Scores); v2.31: Sync mit co2 v1.19 (I41); v2.30: Sync mit co2 v1.18; v2.29: F-Gas-Schicht −1,2; v2.28: CH₄-Schicht −4,28; v2.27: N₂O-Schicht −0,49; v2.26: Sync mit co2 v1.17; v2.25: MSA-Werte zurückgezogen; v2.24: Sync mit co2 v1.16, Monte Carlo neu; v2.23: Sync mit co2 v1.15 (D21 Moor), Monte Carlo neu; v2.22: Sync mit co2 v1.14 (C11 Strom-Deckel); v2.21: J-Werte quellengeprüft; v2.20: Sync mit co2 v1.13 (D20); v2.19: Sync mit co2 v1.12, Monte Carlo neu; v2.7: GWP100 auf IPCC AR6 korrigiert (CH₄ −7,38 · N₂O −5,77 Gt CO₂eq/a); v2.12: Querschnitts-Auflage Just Transition (keine Wertänderung); v2.17: S und C nur mit Beleg; v2.18: Sync mit co2_master v1.11 |
| `canon/data/zu_pruefen.yaml` v0.1 | ⏳ PROGNOSE — Hebel ohne Beleg mit Potenzialrechnung, zählt nie in eine Summe |
| `canon/data/boden_arten_profil.yaml` v0.3 | ✅ CURRENT — Wirkung auf Boden und Arten, mit nichts verrechnet; die meisten Felder noch ? |
| `canon/de/04_Band4_Anwendungen_v4.2.md` | ✅ CURRENT — Anwendungs-Kanon |
| `canon/de/HEBEL_KATALOG_v1.0.md` (v1.27) | ✅ CURRENT — Hebel-Index |
| `canon/de/06_framework_extensions_v2.0_SECJ.md` | ✅ CURRENT — autoritative SEC-J-Spec |
| `canon/METHOD_POSITIONING.md` | ✅ CURRENT (Entwurf) — Reviewer-Supplement: Einordnung ggü. MCDA/IAM/RDM (LIMITATIONS #14) |
| `canon/LEVER_SELECTION.md` | ✅ CURRENT (Entwurf) — Reviewer-Supplement: Hebel-Aufnahme-/Ausschluss-Kriterien (LIMITATIONS #15) |
| `studies/SENSITIVITY_2026-05-30/` | ⚠️ Stand impact v2.14 (E-Werte vor der Neubewertung vom 2026-12-19) — Gewichts-Sensitivitätsanalyse (reproduzierbar, seed=42); adressiert LIMITATIONS #5/#12 |
| `studies/INPUT_SENSITIVITY_2026-10-14/` | ✅ CURRENT — Input-Sensitivität pro Hebel (Tornado + Varianz-Zerlegung, seed 42, identische Draws wie Headline): Treiber seit 2026-12-22: Umsetzungsrate > Rebound > C11 > Material-Engpässe > Overlap C (vorher Umsetzungsrate > Schicht 3 > Rebound > Overlap B > B07 > C11). Roadmap Paket 1 |
| `studies/SECJ_INDEPENDENT_TEST_2026-10-14/` | ⏳ GEPLANT — Protokoll 2.0 für einen unabhängigen SEC-J-Test (12 verblindete Hebel und 4 schwache Vergleichsfälle; entscheidend sind Übereinstimmung der Externen und Trennschärfe, Autorenwerte nur zum Vergleich; `canon/decisions/DEC_2026-12-20_unabhaengiger_test_optionen.md`). **Noch keine Daten.** Roadmap Paket 2 |
| `studies/NATUR_TOR_2026-12-19/` | ✅ CURRENT (KI-Ersteinschätzung, kein unabhängiges Review) — Natur-Tor für C11, C12, B12, D19, K03; nannte als Nebenbefund die CO₂-Werte von D19 und K03 (am selben Tag korrigiert, `DEC_2026-12-19_d19_k03_flaechenrechnung`) |
| `studies/ILLUSTRATIVE_CASES_2026-05-30/` | ✅ CURRENT (**Proof-of-Concept, KEINE Validierung**; N=7, Skala 0,085–0,94) — illustrative retrospektive Konkordanz-Probe + Failure-Mode-Lokalisierung (Großer Sprung · PKW-Maut · Open-House-Masken · ASFINAG · Apollo · Währungsreform); nicht verblindet/nicht powered, Validierungs-Roadmap im Report §7; adressiert LIMITATIONS #13 |
| `studies/CONSISTENCY_MATRIX_2026-05-30/` | ✅ CURRENT (Erst-Entwurf) — 44×44 Hebel-Konsistenz-/Konflikt-Matrix (121 Kanten, C-Achse auditierbar); adressiert LIMITATIONS #16 |
| `studies/CARBON_FLOW_2026-05-30/` | ✅ CURRENT — Carbon-Flow-Sankey (Brutto −28,24 → Netto-Median −15,0, Overlaps bereinigt; aktualisiert 2026-12-22); adressiert LIMITATIONS #2/#16, Q4 |
| `studies/PV_DEMO_2026-05-30/` | ✅ CURRENT (Methodik-Demo) — PV-Claim-Detektion + Modul-Routing (Blüm, Weidel); Behauptungs-Ebene, ≠ Maßnahmen-OoS |
| `canon/de/SECJ_SPEC_v1.0.md` | ❌ DEPRECATED (Header gesetzt) |
| `manuscript/peer_reviews/GEM_SYSTEM_PROMPT_PS_Universal_v1.1.md` | ⚠️ NICHT-KANONISCHES PARADIGMA — W_min-Hart-Gate-Screening-Gem (2026-03-29); Repo-Kanon nutzt PS-U-2.0-**Summenformel**. Paradigma-Hinweis im Header gesetzt; eigenständiges Screening-/Debug-Werkzeug, **keine** kanonischen SEC-J-Scores. *(Drift vom `spec_consistency_audit.py` derzeit nicht erfasst — Paradigma-Check ist offener Linter-Punkt.)* |
| `canon/data/README_MULTI_IMPACT.md` | ⚠️ SNAPSHOT 2026-01-24 — Metrik-Beschreibung gültig, Werte/Pfade historisch; −64,5 ist DEPRECATED (siehe §2) |
| `canon/de/05_Band5_*` (v3.1) | ✅ SEC-J-Gewichte 2026-05-29 auf PS-U 2.0 STANDARD reconciled (PR #18); enthält weiterhin −50,7-Snapshots als historische Werte (siehe §2); Anhang-A-Tabelle als Legacy-3-Achsen-SEC markiert |
| `canon/docs/BAND5_INTEGRATION_H01.md` | ⚠️ Snapshot 2026-01-24 (−50,7 / −64,5 / 30 Apps), Banner gesetzt |
| `manuscript/MANUSCRIPT_DRAFT_v0.1*` | ⚠️ Submitted-Snapshot — nur mit Corrigenda zitieren: Formel (`CORRIGENDUM_2026-04-27`+`2026-05-28`) + Zahlen/Struktur (`CORRIGENDUM_2026-05-30` → `CORRIGENDUM_2026-10-14` → `CORRIGENDUM_2026-12-12` → `CORRIGENDUM_2026-12-19` → `CORRIGENDUM_2026-12-20` → `CORRIGENDUM_2026-12-20_INDIRECT_DOMAINS`) + E-Werte/Durchschnitte (`CORRIGENDUM_2026-12-20_E_SCORES`) + Rechen- und Zählfehler, Schwellen, Supplement-Pfade (`CORRIGENDUM_2026-12-21`) |
| `manuscript/MANUSCRIPT_CONSOLIDATED_v0.2.md` | 🛠️ Konsolidierter Entwurf (2026-12-12, Werte Stand 2026-12-20, korrigiert 2026-12-21, nicht eingereicht): Headline-Werte nach diesem STATUS, Formel SEC-J STANDARD, Verdict-Schwellen nach PS-U 2.0; Tabellen 1/2 aus den YAML erzeugt, Tabellen 1a/2a und Agentic-Zahlen als Legacy-Snapshot markiert. Faktische Fehler aus dem KI-Blind-Review vom 2026-12-21 behoben, methodische Befunde offen (§4) |
| `manuscript/peer_reviews/Gutachten3_Blind_v0.2_2026-12-21.md` | 🛠️ INTERN — KI-Blind-Review von v0.2 (KI-Selbstprüfung, kein unabhängiges Review); Empfehlung „reject in der vorliegenden Form“ |
| `canon/en/CORRIGENDUM_2026-12-21.md` | ✅ CURRENT — Rechen- und Zählfehler in v0.1 (n = 40 gegen 35 + 1 in den Tabellen, Legacy-Statistik, Agentic-Mittel über dem Maximum, Business Case), Verdict-Schwellen nach PS-U 2.0, Supplement-Pfade. Keine Wertänderung |
| `canon/en/CORRIGENDUM_2026-05-30.md` | ✅ gültig für v0.1 → v1.5 (n/Domänen/SEC-J-Ø); CO₂-Zahlen fortgeschrieben durch 2026-10-14 |
| `canon/en/CORRIGENDUM_2026-12-19.md` | ✅ CURRENT (Summen ersetzt durch `CORRIGENDUM_2026-12-20`) — D19/K03-Flächenrechnung (−57,05 → −56,56; netto −42,2 → −41,9; alle Treibhausgase netto −51,2 → −50,9) |
| `canon/en/CORRIGENDUM_2026-12-20.md` | ✅ CURRENT (Summen ersetzt durch `CORRIGENDUM_2026-12-20_INDIRECT_DOMAINS`) — K01/K02/K04 hergeleitet (−56,56 → −56,20; netto −41,9 → −41,6; alle Treibhausgase netto −50,9 → −50,7) |
| `canon/en/CORRIGENDUM_2026-12-22_I41_ELECTRIC_CARS.md` | ✅ CURRENT — neuer Hebel I41 −0,40; −27,84 → −28,24; netto −14,7 → −15,0; alle Treibhausgase netto −19,1 → −19,3 |
| `canon/en/CORRIGENDUM_2026-12-22_B08_B13_I33.md` | ✅ CURRENT (Summen ersetzt durch `CORRIGENDUM_2026-12-22_I41_ELECTRIC_CARS.md`) — B08, B13 nicht belegt, I33 −0,6; −30,04 → −27,84; netto −16,1 → −14,7; alle Treibhausgase netto −20,5 → −19,1 |
| `canon/en/CORRIGENDUM_2026-12-22_F_GAS_LAYER.md` | ✅ CURRENT (Summen ersetzt durch `CORRIGENDUM_2026-12-22_B08_B13_I33.md`) — F-Gas-Schicht −0,7 → −1,2; alle Treibhausgase brutto −35,51 → −36,01, netto −20,2 → −20,5 |
| `canon/en/CORRIGENDUM_2026-12-22_CH4_LAYER.md` | ✅ CURRENT (Treibhausgas-Summen ersetzt durch `CORRIGENDUM_2026-12-22_B08_B13_I33.md`) — Methan-Schicht −7,38 → −4,28; alle Treibhausgase brutto −38,61 → −35,51, netto −22,7 → −20,2 |
| `canon/en/CORRIGENDUM_2026-12-22_N2O_LAYER.md` | ✅ CURRENT (Treibhausgas-Summen ersetzt durch `CORRIGENDUM_2026-12-22_B08_B13_I33.md`) — Lachgas-Schicht −5,77 → −0,49; alle Treibhausgase brutto −43,89 → −38,61, netto −26,7 → −22,7 |
| `canon/en/CORRIGENDUM_2026-12-22_B12_BIOMASS.md` | ✅ CURRENT (Treibhausgas-Summen ersetzt durch `CORRIGENDUM_2026-12-22_B08_B13_I33.md`) — B12 Biomasse nicht belegt; −32,54 → −30,04; netto −17,7 → −16,1; alle Treibhausgase netto −28,3 → −26,7 |
| `canon/en/CORRIGENDUM_2026-12-22_EVIDENCED_LEVERS.md` | ✅ CURRENT — fünf belegte Hebel neu (C15, D14, D22, I39, I40); −30,30 → −32,54; netto −16,3 → −17,7; alle Treibhausgase netto −26,9 → −28,3 |
| `canon/en/CORRIGENDUM_2026-12-21_PEATLAND_D21.md` | ✅ CURRENT (Summen ersetzt durch `CORRIGENDUM_2026-12-22_EVIDENCED_LEVERS`) — neuer Hebel D21 Moorschutz und Wiedervernässung −1,072, D16 −3,762 → −3,368 (Moor-Wiederherstellung verschoben); −29,62 → −30,30; netto −15,9 → −16,3; alle Treibhausgase netto −26,4 → −26,9 |
| `canon/en/CORRIGENDUM_2026-12-21_POWER_CAP_C11.md` | ✅ CURRENT — C11 Erneuerbare −15,0 → −11,04 (80 % × 13,8 Gt Strom-CO₂, IEA 2025), Domäne C −12,3 → −11,04; −30,88 → −29,62; netto −16,7 → −15,9; alle Treibhausgase netto −27,2 → −26,4 |
| `canon/en/CORRIGENDUM_2026-12-21_DEFORESTATION_D16.md` | ✅ CURRENT (Summen ersetzt durch `CORRIGENDUM_2026-12-21_POWER_CAP_C11`) — neuer Hebel D20 Entwaldungsstopp −2,897, D16 −5,0 → −3,762 (beide Griscom et al. 2017); −29,22 → −30,88; netto −15,6 → −16,7; alle Treibhausgase netto −26,2 → −27,2 |
| `canon/en/CORRIGENDUM_2026-12-21_FURTHER_CO2_ITEMS.md` | ✅ CURRENT — B07 −23 → −3,7 (Domäne B −14,6 → −9,8), J01, I34 und C-2026-008 nicht belegt, weiche Vermeidung −28,5 gestrichen, Schicht 2/3 bereinigt (−40,32 → −29,22; netto −31,6 → −15,6; alle Treibhausgase netto −40,6 → −26,2) |
| `canon/en/CORRIGENDUM_2026-12-20_INDIRECT_DOMAINS.md` | ✅ CURRENT (Summen ersetzt durch `CORRIGENDUM_2026-12-21_FURTHER_CO2_ITEMS`) — indirekte Domänen A, E bis H nicht mehr addiert, D17 Hanf −0,12 vorläufig (−56,20 → −40,32; netto −41,6 → −31,6; alle Treibhausgase netto −50,7 → −40,6) |
| `canon/en/CORRIGENDUM_2026-12-20_E_SCORES.md` | ✅ CURRENT — S, E und C nur noch mit Beleg, SEC-Ø 0,914 und SEC-J-Ø 0,90 nicht mehr berechenbar, Just-Transition-Auflage |
| `canon/en/CORRIGENDUM_2026-12-12.md` | ✅ gültig für die Baseline 55 → 57,7 Gt; Prozentwerte durch 2026-12-19 fortgeschrieben (Schicht 1 = 98,9 %, Gesamtpotenzial 148,3 %) |
| `canon/en/CORRIGENDUM_2026-10-14.md` | ✅ gültig für Werte; Prozentwerte durch 2026-12-12 fortgeschrieben; v1.5 → v2.3: D18-Drift-Resolution (−58,6 → −57,05; netto −43,2 → −42,2), GWP100 AR6, all-GHG-Werte |
| `manuscript/JOURNAL_SUBMISSION_PACKAGE.md` | ⚠️ Ziel-Journal revidiert (Nature → ESG) |
| `manuscript/RESPONSE_TO_REVIEWERS_PREP.md` | 🛠️ INTERN — Vorbereitungs-Doku (nicht Teil der Einreichung); konsolidiert wahrscheinliche Reviewer-Einwände + Antworten |

---

## 6. Drift-Kontrolle

- **Probatio Consistentia v0.5** (13 Checks) (`_tools/spec_consistency_audit.py`) prüft Cross-File-Konsistenz (SEC-J-Formel-Varianten, reduktion_hart-Sync, DEPRECATED-Marker, Band 4 ↔ YAML) und seit 2026-10-14 YAML-geparst: CO₂-Aggregate, abgeleitete Zähler, co2 ↔ impact-Sync, GWP100 = IPCC AR6, SEC-J-Formel/Veto/Warnschwelle, Quellpfade + SHA-256.
- **CI:** `.github/workflows/data-consistency.yml` führt `spec_consistency_audit.py --ci` bei jedem Push auf `main` und jedem PR aus. Blockierend sind die deterministischen Daten-Checks (2, 5–13); die heuristischen Checks 1/3/4 erscheinen nur als Hinweis.
- Diese STATUS-Datei ist bei jeder Headline-Wert- oder Methoden-Änderung **mit-zupflegen** (Anti-Drift-Konvention).

---

*Bei Konflikt zwischen dieser Datei und Fließtext-Dokumenten gewinnen diese Datei + die `canon/data/*.yaml`-SSoT. Fließtext-Bände sind Lesefassung, nicht Wertequelle.*
