# PROVOLUTION HEBEL-KATALOG v1.0

**Status:** Kanonische Index-Datei für alle Hebel im Provolution-Framework
**Version:** 1.0
**Datum:** 2026-05-09
**Erstellt in:** Phase 6D-D.4 (Resolution von G4-Block, siehe `01_STRATEGIE/DECISIONS/DEC_2026-05-09_hebel_set_canonical.md`)

---

## Zweck

Diese Datei ist die **konsolidierte Hebel-Liste** für Provolution. Sie löst die SET-Drift zwischen drei vorigen Quellen auf (Band 4 v4.2 = 30 Apps, YAML co2_master.yaml = 35 Einträge, MASTER_INDEX_ANWENDUNGEN.md = 40 Einträge in 17 IDs divergent).

**Architektur-Entscheidung (Option c aus DEC_2026-05-09):** Hebel-Katalog ist die SSoT für `was IST ein Hebel`. Detail-Inhalte bleiben in Band 4 v4.2 (kanonische Beschreibungen) bzw. STUB-Files; CO2-Werte bleiben in `canon/data/co2_master.yaml`. Der Katalog **referenziert** beide, **dupliziert nicht**.

---

## Status-Klassen

| Status | Bedeutung |
|---|---|
| `band4-canonical` | In Band 4 v4.2 dokumentiert (Hauptkanon-Beschreibung) |
| `stub` | STUB-File existiert in eigenem Verzeichnis (I33/I34/J01); Band-4-Beschreibung ausstehend |
| `yaml-only` | In YAML mit quantifiziertem CO2-Wert, aber **noch nicht** in Band 4 (Aufnahme in Band 4 v4.3 = eigene Sub-Phase) |
| `community-integration` | Über AGENTIC_INTEGRATE-Pipeline akzeptiert; nicht Teil von A-J Hebel-Domains |

---

## Hebel-Liste (n=43 inkl. 5 Communities)

### Domain A — Governance & Steuerung (6)

*CO₂-Werte indirekt: Wirkung über andere Hebel, nicht in der Summe (seit 2026-12-20).*

| ID | Band 4 v4.2 Name | YAML Tag | Status | CO2 Gt/yr | Drift-Note |
|---|---|---|---|---:|---|
| A01 | SEC-PRIORISIERUNG | sec_priorisierung | band4-canonical | -2.0 | konsistent |
| A02 | ENTSCHEIDUNGSKARTE | entscheidungskarte | band4-canonical | -1.5 | konsistent |
| A03 | RISIKOABSCHÄTZUNG | risikoabschaetzung | band4-canonical | -1.8 | ✅ konsistent (Tag-Drift resolved, co2_master v1.3 2026-05-28) |
| A04 | SZENARIEN-VERGLEICH | szenarien_vergleich | band4-canonical | -1.2 | ✅ konsistent (Tag-Drift resolved) |
| A05 | PILOTPROJEKT-FRAMEWORK | pilotprojekt_framework | band4-canonical | -0.9 | ✅ konsistent (Tag-Drift resolved) |
| A06 | SKALIERUNGS-PROTOKOLL | skalierungs_protokoll | band4-canonical | -0.8 | ✅ konsistent (Tag-Drift resolved) |

### Domain B — Material/Produktion (8)

| ID | Band 4 v4.2 Name | YAML Tag | Status | CO2 Gt/yr | Drift-Note |
|---|---|---|---|---:|---|
| B07 | KREISLAUFWIRTSCHAFT | kreislaufwirtschaft | band4-canonical | -3.7 | v1.23: vorher -23.0 ohne Herleitung; jetzt Materialteil nach Ellen MacArthur Foundation 2019; schließt B10 ein |
| B08 | BIOPOLYMERE (HANF) | bio_polymere | band4-canonical | ? | bis 2026-12-22 -1.5, jetzt nicht belegt (`DEC_2026-12-22_b08_b13_i33`) |
| B09 | MATERIALFLUSS-STEUERUNG | materialfluss_steuerung | band4-canonical | -0.5 | ✅ konsistent (v1.5 Drift-Resolution 2026-05-28: Tag wasserstoff/-2.8 → materialfluss_steuerung/-0.5 nach band4-canonical) |
| B10 | ABFALL-ZU-RESSOURCE | abfall_zu_ressource | band4-canonical | -2.0 | ✅ konsistent (v1.5 Drift-Resolution 2026-05-28: Tag ccs/-1.2 → abfall_zu_ressource/-2.0 nach band4-canonical) |
| B11 | — | transformation | yaml-only | -1.8 | nicht in Band 4; YAML seit Commit 6bc312e; Umfang und Wert geprüft 2026-12-22: Brennstoffwechsel und Prozessumstellung, gestützt durch IPCC (1,75 bis 2,91 Gt), `studies/B11_HERLEITUNG_2026-12-22/PRUEFUNG_B11_2026-12-22.md` |
| B12 | — | biomasse | yaml-only | ? | nicht in Band 4; bis 2026-12-22 -2.5 ohne Herleitung, jetzt nicht belegt (`DEC_2026-12-22_b12_biomasse`) |
| B13 | LOKALE ON-DEMAND-FERTIGUNG | lokale_on_demand_fertigung | band4-canonical | ? | bis 2026-12-22 -0.3, jetzt nicht belegt (`DEC_2026-12-22_b08_b13_i33`); neu 2026-05-27 (aus Lesbare-Form integriert) — YAML-Eintrag ausstehend |
| B14 | ENERGIEEFFIZIENZ INDUSTRIE | energieeffizienz_industrie | yaml-only | -0.94 | neu 2026-12-22: IPCC AR6 WGIII Tab. 12.3, 1,14 (±25 %), 2030, nur Brennstoffe, unter 20 USD/t, Überschneidung mit B07 abgezogen. SEC-J nicht bewertet (`canon/decisions/DEC_2026-12-22_b14_industrie_effizienz.md`) |
| B15 | KÄLTEMITTELWENDE | kaeltemittelwende | yaml-only | 0.0 | neu 2026-12-23: kein Zusatz in der CO₂-Schicht, Wirkung steht in der F-Gas-Schicht (-1.2 Gt CO₂e für alle F-Gase, IPCC AR6 WGIII Tab. 12.4). 0.0 heißt nicht „wirkungslos“. Auflage: natürliche Kältemittel zuerst, wegen Trifluoressigsäure. SEC-J nicht bewertet (`canon/decisions/DEC_2026-12-23_b15_kaeltemittelwende.md`) |

### Domain C — Energie & Infrastruktur (5)

| ID | Band 4 v4.2 Name | YAML Tag | Status | CO2 Gt/yr | Drift-Note |
|---|---|---|---|---:|---|
| C11 | ERNEUERBARE INTEGRATION | erneuerbare | band4-canonical | -11.04 | konsistent |
| C12 | ENERGIE-SPEICHERUNG | speicher | band4-canonical | 0.0 | v1.38: kein Zusatz in der CO₂-Schicht, Wirkung steht in C11 (`canon/decisions/DEC_2026-12-26_c12_c14_ermoeglicher.md`). Bis 2026-12-26 -2.1 ohne Herleitung, voll mit C11 verrechnet |
| C13 | SMART GRIDS | smart_grid | band4-canonical | 0.0 | v1.38: kein Zusatz in der CO₂-Schicht, Wirkung steht in C11 (`canon/decisions/DEC_2026-12-26_c12_c14_ermoeglicher.md`). Bis 2026-12-26 -1.8 ohne Herleitung, voll mit C11 verrechnet |
| C14 | DEZENTRALE VERSORGUNG | dezentral | band4-canonical | 0.0 | v1.38: kein Zusatz in der CO₂-Schicht, Wirkung steht in C11 (`canon/decisions/DEC_2026-12-26_c12_c14_ermoeglicher.md`). Bis 2026-12-26 -1.2 ohne Herleitung, voll mit C11 verrechnet |
| C15 | GEBÄUDEBETRIEB | gebaeudebetrieb | yaml-only | -0.70 | neu 2026-12-22: IPCC AR6 WGIII Tab. 12.4, nur direkte Emissionen (0,5–1,0), < 100 USD/t, 2030; Stromteil liegt in C11. Ersetzt die Kandidaten Gebäude-Sanierung und Wärmepumpen. SEC-J nicht bewertet (`canon/decisions/DEC_2026-12-22_belegte_hebel_aufnahme.md`) |

### Domain D — Ernährung & Landnutzung (9)

| ID | Band 4 v4.2 Name | YAML Tag | Status | CO2 Gt/yr | Drift-Note |
|---|---|---|---|---:|---|
| D14 | AGROFORST | agroforst | yaml-only | -0.8 | v1.37: IPCC AR6 WGIII Kap. 7, Agroforestry 0,8 (0,4-1,1), < 100 USD/t, Acker und Weide (`canon/decisions/DEC_2026-12-26_d14_agroforst.md`). Bis 2026-12-26 -0.439: neu 2026-12-22: Griscom et al. 2017, SI Tab. S4, Trees in Croplands (42 % von 1.040 Tg Maximum), < 100 USD/t, 2030. SEC-J nicht bewertet (`canon/decisions/DEC_2026-12-22_belegte_hebel_aufnahme.md`) |
| D15 | REGENERATIVE LANDWIRTSCHAFT | regen_landwirtschaft | band4-canonical | -0.372 | hergeleitet 2026-12-23: Zwischenfrüchte, Griscom et al. 2017 SI Tab. S4; vorher -4.0 ohne Herleitung (`canon/decisions/DEC_2026-12-23_d15_regenerative_landwirtschaft.md`) |
| D16 | CO₂-SENKEN (BODEN) | co2_senken_boden | band4-canonical | -2.3 | v1.36: Aufforstung und Wiederbewaldung 1,2 (Roe et al. 2021) + Biochar 1,1 (IPCC AR6 WGIII Kap. 7) (`canon/decisions/DEC_2026-12-23_d16_wald_biokohle.md`). v1.26: -3.368 = Wiederbewaldung 3,037 + Biochar 0,331 (Griscom et al. 2017, SI Tab. S4, kosteneffizient, 2030); Moor-Wiederherstellung 0,394 nach D21 verschoben (`canon/decisions/DEC_2026-12-21_moorschutz_d21.md`). v1.24: -3.762 mit Moor; vorher -5.0 ohne Herleitung (`canon/decisions/DEC_2026-12-21_entwaldungsstopp_d16.md`) |
| D17 | HANF-ANBAU (NUTZPFLANZE) | hanf_oekosystem | band4-canonical | -0.12 | ⏳ vorläufig, Einzelstudie [Pervaiz und Sain 2003](https://doi.org/10.1016/S0921-3449(02)00173-8), zitiert in [Deng et al. 2026](https://doi.org/10.1016/j.indcrop.2026.124623), S. 7; vorher -2.8 ohne Herleitung (`canon/decisions/DEC_2026-12-20_d17_enabler_co2_vorschlag.md`) |
| D18 | URBANE LANDWIRTSCHAFT | urbane_landwirtschaft | band4-canonical | -0.05 | konsistent (v1.13: Tag `ernaehrung` −1.6 → band4-canonical) |
| D19 | ALGEN-BIORAFFINERIE | algen_bioraffinerie | band4-canonical | -0.0003 | ✅ co2_master v1.9 2026-12-19: -0.3 → -0.0003 (5.000 ha × 30 t × 1,8 t CO₂). ✅ NEU v1.5 2026-05-28: Promotion Kategorie B → A (SEC 0.83 > 0.82); vollintegriert Band 4 v4.2 §5 D-Domain; D-bleibt-Entscheidung (kategoriell anders als K: Bioreaktor vs Ökosystem-Restoration) |
| D20 | ENTWALDUNGSSTOPP | entwaldungsstopp | yaml-only | -2.897 | neu 2026-12-21: Griscom et al. 2017, SI Tab. S4, Avoided Forest Conversion (80 % von 3.603 Tg Maximum), ohne Mangroven, Moore, bewirtschaftete Wälder; Band-4-Konzept ausstehend (`canon/decisions/DEC_2026-12-21_entwaldungsstopp_d16.md`) |
| D21 | MOORSCHUTZ UND WIEDERVERNÄSSUNG | moorschutz_wiedervernaessung | yaml-only | -1.072 | neu 2026-12-21: Griscom et al. 2017, SI Tab. S4: Avoided Peatland Impacts 0,678 (90 % von 754 Tg Maximum) + Peatland Restoration 0,394 (aus D16), kosteneffizient, 2030; vermiedene Emissionen, Senken-Anteil 0; Band-4-Konzept ausstehend (`canon/decisions/DEC_2026-12-21_moorschutz_d21.md`) |
| D22 | ERNÄHRUNGSWANDEL | ernaehrungswandel | yaml-only | 0.0 | neu 2026-12-22: kein Zusatz in der CO₂-Schicht, Wirkung (IPCC 1,7 Gt CO₂e) steht in der CH₄-Schicht. 0.0 heißt nicht „wirkungslos“ (`canon/decisions/DEC_2026-12-22_belegte_hebel_aufnahme.md`) |

### Domain E — Bildung & Bewusstsein (4)

*CO₂-Werte indirekt: Wirkung über andere Hebel, nicht in der Summe (seit 2026-12-20).*

| ID | Band 4 v4.2 Name | YAML Tag | Status | CO2 Gt/yr | Drift-Note |
|---|---|---|---|---:|---|
| E19 | BEWUSSTSEINSBILDUNG | sec_literacy | band4-canonical | -0.8 | YAML-Tag mild abweichend |
| E20 | PARTIZIPATION | partizipation | band4-canonical | -0.6 | ✅ konsistent (Tag-Drift resolved, co2_master v1.3) |
| E21 | GERECHTIGKEITS-MECHANISMEN | gerechtigkeits_mechanismen | band4-canonical | -0.4 | ✅ konsistent (Tag-Drift resolved) |
| E22 | KULTUR-TRANSFORMATION | (nicht in YAML) | band4-canonical | n/a | YAML hat E22 nicht; CO2-Wirkung nicht quantifiziert |

### Domain F — Technologie & Innovation (5)

*CO₂-Werte indirekt: Wirkung über andere Hebel, nicht in der Summe (seit 2026-12-20).*

| ID | Band 4 v4.2 Name | YAML Tag | Status | CO2 Gt/yr | Drift-Note |
|---|---|---|---|---:|---|
| F22 | — | open_innovation | yaml-only | -1.2 | nicht in Band 4; YAML seit Commit 6bc312e |
| F23 | FORSCHUNGS-PRIORISIERUNG | forschungs_priorisierung | band4-canonical | -0.9 | ✅ Tag resolved (co2_master v1.3); ⏳ Wert-Ownership F23/F24 — User-Verifikation offen (total-neutral) |
| F24 | TECH-TRANSFER | (nicht in YAML) | band4-canonical | n/a | YAML hat F24 nicht; CO2-Wirkung nicht quantifiziert |
| F25 | OPEN-SOURCE-INFRASTRUKTUR | (nicht in YAML) | band4-canonical | n/a | YAML hat F25 nicht; CO2-Wirkung nicht quantifiziert |
| F26 | INNOVATION-BESCHLEUNIGUNG | (nicht in YAML) | band4-canonical | n/a | YAML hat F26 nicht; CO2-Wirkung nicht quantifiziert |

### Domain G — Monitoring & Kontrolle (3)

*CO₂-Werte indirekt: Wirkung über andere Hebel, nicht in der Summe (seit 2026-12-20).*

| ID | Band 4 v4.2 Name | YAML Tag | Status | CO2 Gt/yr | Drift-Note |
|---|---|---|---|---:|---|
| G27 | MESS-INFRASTRUKTUR | mrv_system | band4-canonical | -0.3 | konsistent (MRV ≈ Mess-Infrastruktur) |
| G28 | — | ki_monitoring | yaml-only | -0.2 | nicht in Band 4; YAML seit Commit 6bc312e |
| G29 | — | blockchain_tracking | yaml-only | -0.1 | nicht in Band 4; YAML seit Commit 6bc312e |

### Domain H — Meta-Framework & Finanzierung (3)

*CO₂-Werte indirekt: Wirkung über andere Hebel, nicht in der Summe (seit 2026-12-20).*

| ID | Band 4 v4.2 Name | YAML Tag | Status | CO2 Gt/yr | Drift-Note |
|---|---|---|---|---:|---|
| H30 | FINANZIERUNGS-MECHANISMEN | finanzierung | band4-canonical | -0.3 | konsistent |
| H31 | REGULIERUNGS-FRAMEWORK | regulierung | band4-canonical | -0.2 | konsistent |
| H32 | GLOBALE KOORDINATION | koordination | band4-canonical | 0.0 | konsistent |

### Domain I — Mobilität (6)

| ID | Band 4 v4.2 Name | YAML Tag | Status | CO2 Gt/yr | Drift-Note |
|---|---|---|---|---:|---|
| I33 | KREISLAUF-AUTO | kreislauf_auto | band4-canonical | -0.48 | v1.40: ohne Überschneidung mit I39 (`canon/decisions/DEC_2026-12-27_i33_d21_bereinigung.md`), bis 2026-12-27 -0.6; bis 2026-12-22 -1.0, jetzt IPCC Tab. 12.3 (`DEC_2026-12-22_b08_b13_i33`); Promoted 2026-05-28 stub→band4-canonical (Kap. 10 Domäne I in Band 4 v4.2); STUB-File `Kreislauf-Auto/Konzept_Kreislauf-Auto.md` bleibt als ausführliche Konzept-Historie |
| I34 | — (in eigenem File) | kreislauf_lnf | stub | ? | v1.23: vorher -0.3, Rechenfehler im Stub (10 % von I33 = -0.1), nicht belegt; STUB-File `Kreislauf-LNF/STUB_I34_Kreislauf_LNF.md`; Promotion zu band4-canonical analog I33 als Folge-Aufgabe |
| I39 | UMSTIEG AUF ÖPNV UND RAD | umstieg_oepnv_rad | yaml-only | -0.70 | neu 2026-12-22: IPCC AR6 WGIII Tab. 12.3, ÖPNV 0,5 + Rad und E-Bike 0,2 (±50 %), 2030. Ersetzt den Kandidaten G25. SEC-J nicht bewertet (`canon/decisions/DEC_2026-12-22_belegte_hebel_aufnahme.md`) |
| I40 | EFFIZIENZ LKW UND BUS | effizienz_lkw_bus | yaml-only | -0.40 | neu 2026-12-22: IPCC AR6 WGIII Tab. 12.3 (±50 %), 2030. Nicht identisch mit dem Kandidaten I36. SEC-J nicht bewertet (`canon/decisions/DEC_2026-12-22_belegte_hebel_aufnahme.md`) |
| I41 | ELEKTROAUTOS | elektroautos | yaml-only | -0.40 | neu 2026-12-22: IPCC AR6 WGIII Tab. 12.3, 0,5–0,7 (±50 %), 2030, Überschneidung mit I39 und I33 abgezogen. SEC-J nicht bewertet (`canon/decisions/DEC_2026-12-22_i41_elektroautos.md`) |
| I42 | EFFIZIENTE SCHIFFFAHRT | effiziente_schifffahrt | yaml-only | -0.25 | neu 2026-12-23: 39 % laut IPCC AR6 WGIII Kap. 12 SM, ohne Biokraftstoffe, mal 972,8 Mt (OECD, 2024), meist unter 0 USD/t. SEC-J nicht bewertet (`canon/decisions/DEC_2026-12-23_i42_schifffahrt.md`) |
| I43 | EFFIZIENTER LUFTVERKEHR | effizienter_luftverkehr | yaml-only | -0.12 | neu 2026-12-23: untere Grenze der IPCC-Spanne 0,12-0,32 (AR6 WGIII Kap. 12 SM, ohne Biokraftstoffe). SEC-J nicht bewertet (`canon/decisions/DEC_2026-12-23_i43_luftverkehr.md`) |

### Domain J — Konstruktion (1) · band4-canonical seit 2026-05-29

| ID | Band 4 v4.2 Name | YAML Tag | Status | CO2 Gt/yr | Drift-Note |
|---|---|---|---|---:|---|
| J01 | KREISLAUF-GEBÄUDE | kreislauf_gebaeude | band4-canonical | ? | v1.23: vorher -3.0, nicht belegt (Obergrenze graue Emissionen Zement+Stahl in Gebäuden ~2,2 Gt, IPCC AR6), nicht addiert; ✅ v1.5 STUB → band4-canonical: Vollkonzept Band 4 v4.2 KAPITEL 10c mit 13-Sektionen-Format (Embodied-Carbon-Limit + Hempcrete + Hanfbast-Bewehrung + Hanffaser-Dämmung + Material-Pässe); SEC-J 0,93 (PR #13; seit v1.19 nicht berechenbar) |

### Domain K — Marine & Küste (4) · neu 2026-05-28

| ID | Band 4 v4.2 Name | YAML Tag | Status | CO2 Gt/yr | Drift-Note |
|---|---|---|---|---:|---|
| K01 | MANGROVEN-WIEDERHERSTELLUNG | mangroven | band4-canonical | -0.07 | v1.42: Schutz mit heutiger Verlustrate (`canon/decisions/DEC_2026-12-27_kueste_verlustraten.md`), davor -0.16. v1.41: nur kartierte Fläche (`canon/decisions/DEC_2026-12-27_kuesten_hebel.md`), bis 2026-12-27 -0.60. ✅ co2_master v1.10 2026-12-20: -0.75 → -0.60 (Schutz 0,13 + Wiederherstellung 0,47). ✅ v1.5 STUB → band4-canonical: Vollkonzept Band 4 v4.2 KAPITEL 10b mit 8-Sektionen-Format (~5–10 t CO₂/ha/yr; ~14 Mio ha global heute; Restoration-Potenzial 7–10 Mio ha über 30 Jahre) |
| K02 | SEEGRAS-RESTAURATION | seegras | band4-canonical | -0.05 | v1.42: Schutz mit heutiger Verlustrate (`canon/decisions/DEC_2026-12-27_kueste_verlustraten.md`), davor -0.13. v1.41: nur Schutz (`canon/decisions/DEC_2026-12-27_kuesten_hebel.md`), bis 2026-12-27 -0.26. ✅ co2_master v1.10 2026-12-20: -0.35 → -0.26 (Schutz 0,13 + Wiederherstellung 0,12). ✅ v1.5 STUB → band4-canonical: Vollkonzept Band 4 v4.2 KAPITEL 10b (~2–3 t CO₂/ha/yr; ~30 Mio ha global; Restoration sehr arbeitsintensiv aber realisierbar) |
| K03 | KELP-WÄLDER-WIEDERAUFBAU | kelp | band4-canonical | -0.01 | ✅ co2_master v1.9 2026-12-19: -0.20 → -0.01 (5–8 Mio ha × 1–2 t CO₂). ✅ v1.5 STUB → band4-canonical: Vollkonzept Band 4 v4.2 KAPITEL 10b (~1–2 t CO₂/ha/yr + Tiefsee-C-Export; massive Verluste Kalifornien/Tasmanien; Seeigel-Ernte als Voraussetzung) |
| K04 | SALZMARSCHEN-SCHUTZ UND RESTORATION | salzmarschen | band4-canonical | -0.05 | v1.42: Schutz mit heutiger Verlustrate (`canon/decisions/DEC_2026-12-27_kueste_verlustraten.md`), davor -0.08. ✅ co2_master v1.10 2026-12-20: -0.20 → -0.08 (Schutz 0,042 + Wiederherstellung 0,036). ✅ v1.5 STUB → band4-canonical: Vollkonzept Band 4 v4.2 KAPITEL 10b (~6–8 t CO₂/ha/yr — höchste Effizienz pro ha; Schutz > Restoration; UNESCO-Welterbe Wattenmeer als Vorbild) |

**Domain K Total:** -0.18 Gt CO₂eq/yr (davor -0.38; bis 2026-12-27: -0.95; 2026-12-19: -1.31; davor: -1.5)

**Querschnitts-Notiz Marine-Wirkung:** Die direkten Marine-Hebel K01–K04 wirken zusammen mit indirekten Effekten anderer Domains auf das Meer:
- B07 Kreislauf + B08 Hanf-Biopolymere → Mikroplastik-Reduktion in Ozeanen
- D15 Regen-LW + D17 Hanf → Pestizid-/Düngerschwemmen-Reduktion → Meeres-Todeszone-Reduktion
- B13 Lokale On-Demand-Fertigung → reduzierte Container-Schifffahrt → weniger Verschmutzung/Lärm
- C11 Erneuerbare → schrumpfende Erdöl-Förderung → weniger Tanker-Spills

Plus verwandter Hebel **D19 Algen-Bioraffinerie** (AUTO_INTEGRATE Kategorie B Kandidat): industriell-Bioreaktor-basiert, deshalb in D-Domain belassen, nicht in K verschoben. CO₂-Wert seit 2026-12-19: -0.0003 Gt/yr.

**Marine-Domain Reserve-Potenzial bei Voll-Ausbau:** ~-2 bis -3 Gt CO₂eq/yr (Schätzung vom 2026-05-28 mit den alten Werten von D19 und K03, seither nicht neu gerechnet), plus qualitative Co-Benefits (Versauerungs-Stopp, biologische Pumpe, Phytoplankton-Stabilisierung — siehe Bilanz-Studie §11).

### Community-Integrations (5, außerhalb A-J)

| ID | Name (Registry) | Status | CO2 Gt/yr | Decision Date | Quelle |
|---|---|---|---:|---|---|
| C-2026-001 | Photovoltaik-basierte Wasserdesinfektion | community-integration | n/a | 2026-01-22 | `canon/de/04_Band4_Community_Integrations.md` |
| C-2026-003 | Dezentrale Regenwasser-Speicherung (Silos) | community-integration | n/a | 2026-01-22 | `canon/de/04_Band4_Community_Integrations.md` |
| C-2026-004 | Regenwasser-Speicherung mit Schwimmersystemen | community-integration | n/a | 2026-01-22 | `canon/de/04_Band4_Community_Integrations.md` |
| C-2026-007 | Globale Energie-Effizienz als Querschnittsprinzip | community-integration | 0.0 (overlap C11-C14) | 2026-04-18 | `canon/de/04_Band4_Community_Integrations.md` |
| C-2026-008 | Präzisionsfermentation + Hanf-Kaskade | community-integration | ? (vorher -3.0, nicht belegt) | 2026-04-18 | `canon/de/04_Band4_Community_Integrations.md` |

---

## Aggregierte Zahlen (kanonisch)

| Wert | Anzahl | Anmerkung |
|---|---:|---|
| **n_band4_canonical** | 38 | A01-A06, B07-B10, B13, C11-C14, D15-D19, E19-E22, F23-F26, G27, H30-H32, I33, J01, K01-K04 (v1.5: +D19 +K01-K04 +J01) |
| **n_stub** | 1 | I34 (v1.5: K01-K04 + J01 zu band4-canonical promoted) |
| **n_yaml_only** | 17 | B11, B12, B14, B15, C15, D14, D20, D21, D22, F22, G28, G29, I39, I40, I41, I42, I43 (echte Hebel laut DEC_2026-05-09 Q1=(a); B14, C15, D14, D22, I39, I40, I41 seit 2026-12-22; B15, I42, I43 seit 2026-12-23; D20 und D21 seit 2026-12-21) |
| **n_communities_integrated** | 5 | C-2026-001/003/004/007/008 |
| **n_total_kanonisch** | **61** | v1.35: +B15 (=56+5); v1.33: +I43 (=55+5); v1.32: +I42 (=54+5); v1.31: +B14 (=53+5); v1.30: +I41 (=52+5); v1.27: +C15, D14, D22, I39, I40 (=51+5); v1.26: +D21 Moorschutz und Wiedervernässung (=50+1); v1.24: +D20 Entwaldungsstopp (=49+1); v1.5: +D19 (=48+1) |
| **n_domains** | **11** | A–K (Domain K voll-integriert 2026-05-28 v1.5) |
| **n_yaml_quantified** | 53 | YAML SSOT (52 apps + 1 community; abgeleitet, CI-geprüft seit 2026-10-14) — **Subset** des Katalogs |
| CO2-Reduktion (YAML, hart) | -28.32 Gt/yr | v1.30: K01 -0.07, K02 -0.05, K04 -0.05 (vorher v1.29 -28.52). v1.29: K01 -0.16 statt -0.60, K02 -0.13 statt -0.26 (vorher v1.28 -29.09). v1.28: I33 -0.48 statt -0.60 (vorher v1.26 -29.21). v1.26: D14 -0.8 statt -0.439 (vorher v1.25 -28.85). v1.25: D16 -2.3 statt -3.368 (vorher v1.23 -29.92). v1.23: D15 -0.372 hergeleitet, zählt zusätzlich (vorher v1.22 -29.55). v1.22: I43 Effizienter Luftverkehr -0.12 neu (vorher v1.21 -29.43). v1.21: I42 Effiziente Schifffahrt -0.25 neu (vorher v1.20 -29.18). v1.20: B14 Energieeffizienz Industrie -0.94 neu (vorher v1.19 -28.24). v1.19: I41 Elektroautos -0.40 neu (vorher v1.18 -27.84). v1.18: B08, B13 nicht belegt, I33 -0.6 (vorher v1.17 -30.04). v1.17: B12 Biomasse nicht belegt (vorher v1.16 -32.54). v1.16: C15 -0.70, I39 -0.70, D14 -0.439, I40 -0.40, D22 0.0 neu (vorher v1.15 -30.30). v1.15: D21 Moorschutz und Wiedervernässung -1.072 neu, D16 -3.762 → -3.368 (vorher v1.14 -29.62). v1.14: C11 -15.0 → -11.04 (Strom-Deckel, IEA) (vorher v1.13 -30.88). v1.13: D16 -3.762 (Griscom 2017), D20 Entwaldungsstopp -2.897 neu (vorher v1.12 -29.22). v1.12, ohne die indirekten Domänen A, E bis H (-13.2 Gt) und ohne die nicht belegten J01, I34, C-2026-008; B07 -3.7, Domäne B -9.8 (vorher v1.11 -40.32; v1.10 -56.20; v1.9 -56.56; v1.7 -57.05; v1.3 -58.6; v1.2 -59.8) |

---

## Zu prüfen (Prognose, zählt nicht)

Einundzwanzig Einträge ohne ausreichenden Beleg stehen in `canon/data/zu_pruefen.yaml`: Holzbau, grüner Wasserstoff, CO₂-Abscheidung Industrie, klinkerarmer Zement (neu 2026-12-22), Brennstoffwende der Schifffahrt (neu 2026-12-23), weniger fliegen, Kondensstreifen vermeiden und E-Kerosin (alle neu 2026-12-23), weiterer Bodenaufbau auf Acker und Weide (neu 2026-12-23), Wiederherstellung von Mangroven und von Seegras (beide neu 2026-12-27), Ersatz von Dieselgeneratoren (Teil von C14, neu 2026-12-26), elektrische Lkw und Busse, Grüngürtel, sichere Nutzung belasteter Böden mit Hanf, Tempo-Assistent (I35), Resiliente Städte (ohne Zahl), Nachhaltige Biomasse B12 (ohne Zahl), Biopolymere B08, On-Demand-Fertigung B13, Bodensanierung metallbelasteter Äcker (ohne Zahl). Die achtzehn mit Potenzialrechnung ergeben zusammen -0.7 bis -6.6 Gt CO₂e/yr. B08, B12 und B13 bleiben unter den 61 Hebeln, die übrigen gehören nicht dazu. Alle zählen in keiner Summe mit.

---

## Bekannte Drifts (Phase 6E nach Phase-6D-Abschluss)

1. **A03-A06 YAML-Tag-Drift** — ✅ **RESOLVED v1.3 2026-05-28** (in HEBEL_KATALOG v1.12 2026-05-30 nachgezogen): Tags `transparenz/partizipation/konfliktloesung/kompetenz` → `risikoabschaetzung/szenarien_vergleich/pilotprojekt_framework/skalierungs_protokoll` (Band-4-konform) in `co2_master.yaml`. CO₂-Werte + Domain-A-Total (−8.2) unverändert — Tag-Rename ist total-neutral.

2. **B09/B10 inhaltliche Drift** — ✅ **RESOLVED v1.5 2026-05-28**. Auflösung: YAML auf band4-canonical-Inhalte korrigiert (B09 = materialfluss_steuerung -0.5; B10 = abfall_zu_ressource -2.0). Vormals zugeordnete Wasserstoff (-2.8) und CCS (-1.2) zurückgestellt als separate zukünftige Hebel-Kandidaten — H2 partial in B11_transformation -1.8 abgedeckt (enthält H2-Direktreduktion), CCS bekommt eigenen Slot bei späterer Promotion. Netto-Effekt auf Bilanz: +1.5 Gt (weniger Reduktion) → reduktion_hart -59.8 → -58.6 (kombiniert mit D19 -0.3).

4. **D18 Tag- und Wert-Drift** — ✅ **RESOLVED co2_master v1.7 2026-10-14** (`canon/decisions/DEC_2026-10-14_d18_band4_canonical.md`): YAML führte `D18_ernaehrung −1.6` ohne jede Herleitung (erstmals v1.1, nicht in Band 4/5, nicht im ChatGPT-Archiv); Band 4 v4.2 D18 = URBANE LANDWIRTSCHAFT, Transport-CO₂ −50 Mt/Jahr. Korrektur auf band4-canonical −0.05 (Präzedenz B09/B10). Domain D −9.7 → −8.15; reduktion_hart −58.6 → −57.05. Der Ernährungs-/Tierhaltungs-Effekt steht in der CH₄-Schicht (`impact_master.yaml`), all-GHG daher praktisch unverändert.

3. **E20/E21/F23 YAML-Tag-Drift** — ✅ **RESOLVED v1.3 2026-05-28** (Doku v1.12 2026-05-30): E20 `klima_bildung`→`partizipation`, E21 `erfahrungslernen`→`gerechtigkeits_mechanismen`, F23 `tech_transfer`→`forschungs_priorisierung` in `co2_master.yaml`, total-neutral. **Rest-Vorbehalt F23:** ob der −0.9-Wert F23 (FORSCHUNGS-PRIORISIERUNG, band4-canonical, quantifiziert) oder F24 (TECH-TRANSFER, band4-canonical, unquantifiziert) zuzuordnen ist — Default konservativ F23; User-Verifikation offen, Domain-F-Total (−2.1) in jedem Fall unverändert.

4. **YAML-only Hebel (B11, B12, F22, G28, G29)** — Aufnahme in Band 4 v4.3 als eigene Sub-Phase. Inhaltliche Beschreibungen (Detail-Texte) zu schreiben.

5. **Band 4-only Hebel (E22, F24, F25, F26)** — CO2-Werte erheben oder explizit als "non-quantified" markieren. Bei Aufnahme in YAML: Q2-Konvention `co2_impact: 0` vermeiden (siehe DEC_2026-05-09).

6. **STUB-Hebel (I33, I34, J01)** — Aufnahme in Band 4 v4.3 als eigene Sub-Phase, basierend auf STUB-Files in `Kreislauf-Auto/`, `Kreislauf-LNF/`, `Kreislauf-Gebaeude/`.

7. **B13 YAML-Eintrag ausstehend (neu 2026-05-27)** — `LOKALE ON-DEMAND-FERTIGUNG` ist in Band 4 v4.2 voll ausgeschrieben (band4-canonical), aber noch nicht in `canon/data/co2_master.yaml` ergänzt. CO2-Wert: -0.2 bis -0.5 Gt/Jahr (Bandbreite, konservativ).

8. **D17a Multiplikator-Aspekt (neu 2026-05-27)** — `Mehrfachernte` ist als Sektion 9 innerhalb des D17-Eintrags dokumentiert, nicht als eigener Hebel. Falls künftig als eigenständiger Slot benötigt, ID D17a reserviert. SEC-Implikation: positive S/E, bedingt C (Boden-Regenerations-Trade-off).

9. **D17b Strategie-Differenzierung (neu 2026-05-27)** — `Faser-/Regen-/Phyto-Gleis` als Anbau-Strategie-Differenzierung in D17 Sektion 10 dokumentiert, nicht als eigener Hebel. ID D17b reserviert. Verlust-Bilanz beim Regen-Gleis: nur 10–30% des Pflanzen-C stabilisiert als Humus, Rest aerob veratmet (für höhere Stabilisierungsraten siehe D16/Biochar). Phyto-Caveat: Biomasse auf kontaminierten Böden muss separat entsorgt werden, sonst kehren Schadstoffe in den Boden zurück.

10. **I33 Promotion stub→band4-canonical (neu 2026-05-28)** — Kreislauf-Auto-Konzept aus Probatio-Systemica-2.0-Analyse voll im Band-4-Format ausgeschrieben in Kapitel 10 "Domäne I — Mobilität" mit 13 Sektionen. Korrigiert gegenüber ursprünglichem STUB: Bausteine sind modular einführbar, nicht physikalisch zwingend voneinander abhängig (Motorsport-Belege: F1/Super Formula/FIA-Crash-Box). Tempolimit und Vmax-Drosselung haben eigenständige Begründungen (Auslegung↔Nutzung, Straftaten-Anreiz, Sicherheit). YAML-Eintrag in `co2_master.yaml` ausstehend.

11. **Band-4-Kapitel-Umnummerierung (2026-05-28)** — Bei I33-Promotion neu eingefügtes "Kapitel 10: Domäne I" hat alte Kapitel 10/11/12 (Integration/Cross-References/Fallbeispiele-Index) zu 11/12/13 verschoben, inkl. Sub-Sektionen 10.x→11.x und 11.x→12.x. Backup vor Umnummerierung: `04_Band4_Anwendungen_v4.2.md.bak_2026-05-28_pre-I33`.

12. **Domain K Marine & Küste neu (2026-05-28)** — ✅ **RESOLVED v1.5 2026-05-28**. STUB-File `Marine-Kueste/STUB_K_Marine_Kueste.md` angelegt; K01-K04 als band4-canonical promoviert, Vollkonzepte in Band 4 v4.2 KAPITEL 10b mit 8-Sektionen-Format (Definition / SEC-Nachweis / Wirkung / Ressourcen / Skalierung+Fallbeispiele / Cross-Refs). Pilot-Projekt-Register angelegt für alle 4 Sub-Hebel. Re-Numbering der nachfolgenden Kapitel in Band 4 v4.3 vorgesehen (pragmatisches Workaround "KAPITEL 10b" vermeidet Cross-Reference-Drift).

13. **PF-Report v1.0.1 externe Methodik-Prüfung CO₂-Bilanz (2026-05-28)** — CO₂-Bilanz-Studie v1.1 durch Probatio-Systemica-Modul der Probatio Familia geprüft. Verdict: TEILBESTANDEN — alle vier kritischen Ebenen E1/E3/E6/E8 bestanden; E4 Datenlage und E7 Skalierung als ⚠️ markiert wegen YAML-Drifts (siehe Drift-Items 1–3), fehlender Monte-Carlo-Unsicherheits-Propagation und ausstehender Sensitivitätsanalyse bei 50 %-Umsetzung. ✅ **E4 und E7 in v1.4/v1.5 adressiert** durch Monte-Carlo-Skript + Stresstest-Szenario S. Dokumentation in `STUDIES/CO2_BILANZ_2026-05-28/PF_REPORT_v1.0.1_2026-05-28.md`.

14. **PF-Report v1.0.1 externe Methodik-Prüfung AUTO-INTEGRATE (2026-05-28 spät)** — Kandidaten-Bündel `08_INDEX/AUTO_INTEGRATE_KANDIDATEN.md` durch Probatio-Systemica-Modul der Probatio Familia geprüft. Verdict: TEILBESTANDEN — alle vier kritischen Ebenen E1/E3/E6/E8 bestanden; drei ⚠️ in nicht-kritischen Ebenen: (E2) G26 Resiliente Städte braucht klarere Adaptation-Wirkungsmetrik (statt CO₂-Reduktion); (E4) SEC-Scores ausstehend bei D17a, B-neu, I35, I36; (E7) B11 Industrielle Transformation H₂-abhängig, Re-Bewertung ~2028 (bereits in Kategorie C dokumentiert). Vollständiger Report: `STUDIES/AUTO_INTEGRATE_AUDIT_2026-05-28/PF_REPORT_v1.0.1_2026-05-28.md`.

**Adressierungs-Status E4 (Stand 2026-05-28 spät-Nacht):**
- ✅ **I35 PS-U-vollberechnet (2026-05-28):** Verdict TRAGFÄHIG, SEC 0,84 (S 0,85 / E 0,90 / C 0,80 / J 0,80) — Promotion-fähig (> 0,82 Schwelle). Report: `STUDIES/AUTO_INTEGRATE_AUDIT_2026-05-28/PS_U_REPORT_I35_2026-05-28.md`
- ⚠️ **I36 PS:FULL-bewertet (2026-05-28):** Verdict TEILBESTANDEN, SEC 0,85-Schätzung bestätigt aber empirische Fundierung (Materialbelastbarkeit + Antriebs-Roadmap) noch ausstehend. **Empfehlung: hinter I34-Promotion zurückstellen.** Report: `STUDIES/AUTO_INTEGRATE_AUDIT_2026-05-28/PS_REPORT_I36_2026-05-28.md`. **Zusatz-Befund:** PS:FULL bewertete neben I36 auch die Gesamt-Roadmap und bestätigte alle vier kritischen Ebenen (E1/E3/E6/E8) — die Integrations-Strategie selbst ist methodisch validiert (über die Einzel-Hebel-Bewertung hinaus).
- ⏳ **D17a + B-neu/B13 zu PS 3.0 Gemini geroutet (2026-05-28):** Routing-Trace `STUDIES/AUTO_INTEGRATE_AUDIT_2026-05-28/PS_3.0_ROUTING_D17a_B13.md`, Rückkanal ausstehend.

15. **PS-U 2.0 SEC-J-Nachrüstung des kompletten Kanons (2026-05-28 spät-Nacht)** — User-PF-Sitzung hat die architektonische Lücke geschlossen: Band 4 v4.2 hatte vor 2026-05-10 (Verankerung der PS-U 2.0 SEC-J-Spec) nur SEC-Werte, kein J. PF-Audit-Sitzung 2026-05-28 (PS-U:STANDARD + PS-U:JUSTICE in Gemini) hat alle Hebel der Domains B, C, D **individuell** mit J-Scores + SEC-J nachgerüstet (13 Hebel kalkuliert) und Domains A, E, F, G, H **batch-bewertet** (Domain-Ø). Verdict: **KANON VOLLSTÄNDIG AUF SEC-J v2.0 AKTUALISIERT** — Gesamt-Ø SEC-J = 0,91; kein J<0,50-Veto ausgelöst; **B09 J=0,72 + C12 J=0,82 als Warnschwellen** dokumentiert mit Implementierungs-Auflagen. **Zentralisiert in:** `canon/data/impact_master.yaml` v2.3 TEIL 6.5 `sec_j_scores`. Vollständiger Audit-Bericht: `studies/AI_AUDIT_2026-05-28/PF_SEC-J_NACHRUESTUNG_2026-05-28.md`. **Folge-Sub-Phasen:** Einzelhebel-J-Berechnung für A/E/F/G/H, sowie I33-I36, J01, K01-K04, B11/B12/B13, Kategorie-A-AUTO_INTEGRATE-Kandidaten, Communities. Band 4 §2.SEC-NACHWEIS-Updates für alle 30+ Hebel als eigener Folge-PR.

16. **SECJ_SPEC v1.0 ↔ PS-U 2.0 Spec-Konflikt aufgelöst (2026-05-28 spät-Nacht)** — ✅ **RESOLVED**. ChatGPT-Außenleser-Audit und 4. PF-Report (`SEC-J Multi.md` aus User-Sitzung) haben offengelegt, dass das Repo **zwei nicht-synchrone SEC-J-Spezifikationen** enthielt: (1) `canon/de/SECJ_SPEC_v1.0.md` mit alter Formel `SECJ = 0,40·S + 0,25·E + 0,15·C + 0,20·J` und (2) `canon/de/06_framework_extensions_v2.0_SECJ.md` mit der PS-U 2.0 Erweiterung — `SEC-J(m) = 0,30·S + 0,25·E + 0,30·C + 0,15·J` (STANDARD) und `SEC-J(m, justice) = 0,25·S + 0,15·E + 0,20·C + 0,40·J` (JUSTICE). Die User-PF-Sitzungen nutzten korrekt PS-U 2.0 STANDARD. Auflösung: **SECJ_SPEC_v1.0.md mit DEPRECATED-Markierung** + Verweis auf v2.0 als autoritative Spec; `impact_master.yaml` v2.2 → v2.3 mit `spec_reference` + getrennten `formula_standard` und `formula_justice` Feldern. PR #6/#7-Werte bleiben methodisch korrekt (sie wurden nach PS-U 2.0 STANDARD berechnet). **5. PF-Report (PS:FULL Batch-Domains A/E/F/G/H, 2026-05-28 spät-Nacht):** würdigt diesen Schritt explizit als "Musterbeispiel für E3" (Annahmen-Offenlegung); siehe `studies/AI_AUDIT_2026-05-28/PF_BATCH_DOMAINS_AEFGH_2026-05-28.md`.

17. **PF-Batch-Audit Domains A/E/F/G/H ✅ TRAGFÄHIG (2026-05-28 spät-Nacht)** — 5. konvergenter externer Audit der Sitzung. Bestätigt das Batch-Bündel der 19 Hebel aus Governance, Bildung/Soziales, Innovation, Monitoring und Meta-Framework mit allen 8 E-Ebenen ✅ (inkl. alle 4 kritischen). Wichtige methodische Bestätigung: (a) die heute Abend vollzogene Spec-Auflösung (Drift-Item #16) wird als "Musterbeispiel für E3" gewürdigt; (b) die Domain-Architektur als Enabler-Schicht ist systemisch unverzichtbar; (c) **die Batch-Bewertung (Domain-Ø-J statt Einzelhebel-J) ist methodisch konsistent** — Einzelhebel-J-Erweiterung künftiger Folge-Sub-Phasen wird durch die Tragfähigkeit der Batch-Bewertung **nicht** zur Pflicht, sondern zur sukzessiven Vertiefung. Audit-Bericht: `studies/AI_AUDIT_2026-05-28/PF_BATCH_DOMAINS_AEFGH_2026-05-28.md`.

18. **PF-Batch-Audit Rest-Hebel I/J/K/B SEC-J berechnet (2026-05-29 mittags)** — 6. konvergenter externer Audit nach Gem-Knowledge-Update (2026-05-28 23:59). PS-U:STANDARD-Batch berechnet SEC-J für I33–I36, J01, K01–K04, B11–B13 (12 Hebel) mit den korrekten Repo-Definitionen. Verdict: **TRAGFÄHIG mit punktuellen Auflagen** — kein J<0,50-Veto; 2 neue Warnschwellen: **B11 J=0,78** (Industrielle H2-Transformation — Just-Transition-Auflage) und **B12 J=0,75** (Nachhaltige Biomasse — Tank-oder-Teller / FPIC-Auflage). I33 Kreislauf-Auto, J01 Kreislauf-Gebäude und K01 Mangroven erreichen SEC-J 0,93 (Spitzenwerte). Konsequenz: **individual_calculated wächst von 13 auf 25 Hebel**; Domain-Ø-J neu: I 0,913 · J 0,93 · K 0,913 · B 0,884 (Vollkalkulation Domain B). Audit-Bericht: `studies/AI_AUDIT_2026-05-28/PF_BATCH_RESTHEBEL_SEC-J_2026-05-29.md`. Daten in `canon/data/impact_master.yaml` v2.4 `sec_j_scores`.

19. **B11 Definitions-Korrektur — Hanf-Bio-Reduktionsmittel-Spur wiederhergestellt (PR #14, 2026-05-29 mittags)** — User-Hinweis nach PR #13: die ursprüngliche Provolutions-Planung für B11 enthielt eine Hanf-Bio-Reduktionsmittel-Spur als primären Pfad (Hanf-Biokohle/Pyrolyse als Koks-Ersatz in bestehenden Hochöfen — Drop-in). Diese ist bei der yaml-only-Definition und im PR #13-Audit verloren gegangen. **Industrie-real:** Char Technologies CleanFyre (>85% C-Gehalt, EBC-zertifiziert), Pilotprojekte ArcelorMittal Dofasco + thyssenkrupp 250.000 t/yr ab 2025; EU CBAM macht biogenen Kohlenstoff bis 2030 zwingend. **Methodische Folge:** Drop-in löst das Just-Transition-Problem (PR #13-Warnschwelle J=0,78 entfällt für Pfad A); J steigt erwartet auf ~0,90, SEC-J auf ~0,91. **Status:** B11 in `impact_master.yaml` v2.5 als `pending_re_audit: true` markiert mit `legacy_values_pr13` + `expected_corrected_values`; finale Werte beim nächsten PF-Lauf. Quellen: `studies/SOURCES_2026-05-29/B11_HANF_STAHL_RECHERCHE.md` + `studies/AI_AUDIT_2026-05-28/B11_HANF_KORREKTUR_2026-05-29.md`. **Bonus:** J01 Kreislauf-Gebäude (STUB) hat ebenfalls Hanf-Stahl-Bauspur (Hanfbast-Bewehrung BasEcoCrete, Hempcrete 110 kg CO₂/m³ netto-negativ, Hanffaser-Dämmung) — gleiche Quelle liefert Best-Practice für J01-Promotion zu band4-canonical.

20. **J01 Kreislauf-Gebäude Promotion STUB → band4-canonical (PR #15, 2026-05-29 abends)** — ✅ **RESOLVED**. Direkte Folge von PR #14 + PR #13 (J01 SEC-J 0,93 mit S 0,90 / E 0,92 / C 1,00 / J 0,85 bereits validiert). Vollkonzept Band 4 v4.2 KAPITEL 10c mit 13-Sektionen-Format eingefügt zwischen Domain K (10b) und KAPITEL 11. **Hebel-Inhalte:** fünf modulare Bausteine — Embodied-Carbon-Limit + Passivhaus-Standard / Hempcrete (netto-negativ ~110 kg CO₂/m³) / Hanfbast-Bewehrung (BasEcoCrete-Pfad, Beton-CO₂-Reduktion ~64 %) / Hanffaser-Dämmung (U-Wert ~0,038 W/(m·K), -1,6 kg CO₂/kg) / Material-Pässe + Urban Mining. **Skalierungs-Daten** mit konkreten Lieferanten (IsoHemp, Thermo-Hanf, HempFlax, BasEcoCrete, Stora Enso/KLH) und Fallbeispielen (Marks & Spencer Distribution Centre, École Issy-les-Moulineaux, Mjøstårnet, HoHo Wien). **Regulatorischer Anker:** EU EPBD-Recast 2024 (Whole-Life-Carbon-Reporting ab 2030) und FR RE2020 (Embodied-Carbon-Limit gesetzlich seit 2022) als Pilotstaaten-Spur. Aggregate: n_band4_canonical 37 → 38; n_stub 2 → 1 (nur noch I34); §11.4 "J STUB Konstruktion" → "J band4-canonical Konstruktion v1.5"; Hebel im Kanon insgesamt unverändert 49.

---

## SEC-J-Master-Übersicht (PS-U 2.0)

Individuell kalkulierte SEC-J-Werte (Audit 2026-05-28):

| ID | S | E | C | J | SEC-J | Note |
|---|:---:|:---:|:---:|:---:|:---:|---|
| **B07** Kreislauf | ? | ? | ? | 0,90 | **?** | |
| **B08** Biopolymere Hanf | ? | ? | 0,50 | 0,85 | **?** | Zertifizierungs-Barriere für Kleinbauern beachten |
| **B09** Materialfluss | ? | ? | ? | **0,72** | **?** | ⚠️ Warnschwelle J<0,80 — Algorithmisches-Management-Risiko |
| **B10** Abfall-Ressource | ? | ? | ? | 0,88 | **?** | |
| **C11** Erneuerbare | 0,75 | 0,75 | 0,50 | 0,85 | **0,69** | |
| **C12** Speicher | 0,25 | ? | 0,50 | 0,82 | **?** | ⚠️ Li/Co-Abbau — H31 + Lieferketten-Transparenz zwingend |
| **C13** Smart Grid | ? | ? | ? | 0,88 | **?** | |
| **C14** Dezentral | ? | ? | ? | **0,95** | **?** | |
| **D15** Regen-LW | ? | ? | ? | 0,90 | **?** | |
| **D16** Boden-CO₂ | ? | 0,75 | 0,50 | 0,88 | **?** | G27-Monitoring der Carbon-Payments zwingend |
| **D17** Hanf-Anbau | ? | ? | ? | 0,92 | **?** | |
| **D18** Urbane LW | ? | ? | 0,50 | **0,94** | **?** | |
| **D19** Algen-Bioraffinerie | 0,00 | ? | 0,25 | 0,85 | **?** | |

Batch-bewertete Domain-Durchschnitte (Einzelhebel-Berechnung ausstehend):

| Domäne | Ø J | Ø SEC-J | Note |
|---|:---:|:---:|---|
| **A** Governance | 0,92 | ? | A01/A02 demokratisieren Entscheidungs-Zugang |
| **E** Bildung & Soziales | 0,93 | ? | E21 PS-U:JUSTICE J=0,95 als Justice-Anker |
| **F** Technologie | 0,90 | ? | F25 bricht Patentmonopole |
| **G** Monitoring | 0,90 | ? | |
| **H** Meta-Framework | 0,90 | ? | H31 Internalisierung Externalitäten |

`?` = nicht belegt (S, E, C) bzw. nicht berechenbar (SEC-J, Ø). Das ist kein Urteil über den Hebel. Belegt sind S bei 5, E bei 5 und C bei 12 von 43 Hebeln. Regel, Vergleich und Quelle je Hebel: `canon/decisions/DEC_2026-12-19_E_methode.md` (E) und `canon/decisions/DEC_2026-12-20_s_c_belege_pruefung.md` (S, C).

**Gesamt-Ø SEC-J: nicht berechenbar** (S, E und C nur bei C11 belegt; bis v1.18: 0,90) · **J-Veto-Auslösungen: 0** · **J-Warnschwellen <0,80: 3** (B09 J=0,72 · B11 J=0,78 · B12 J=0,75) · **Flag INEFFIZIENT (E<0,40): 2** (K02, K04, nur auf das Ziel CO₂ bezogen)

### NEU PR #13: Domain I/J/K + Domain B vollständig (PS-U 2.0 STANDARD, 2026-05-29)

| ID | S | E | C | J | SEC-J | Note |
|---|:---:|:---:|:---:|:---:|:---:|---|
| **I33** Kreislauf-Auto | ? | ? | ? | 0,88 | **?** | TCO-Demokratisierung; Reparierbarkeit |
| **I34** Kreislauf-LNF | ? | ? | ? | 0,85 | **?** | Schutz Handwerk/Kleinflotten vor Entwertung |
| **I35** Aktive Geschwindigkeits-Regulation | 0,25 | ? | ? | 0,82 | **?** | J4 vulnerable Verkehrsteilnehmer (Fußgänger/Radfahrer/Kinder) |
| **I36** Kreislauf-Schwere-Nfz | ? | ? | ? | 0,88 | **?** | Leistbarer ÖPNV-Ausbau für finanzschwache Kommunen |
| **J01** Kreislauf-Gebäude | ? | ? | 0,50 | 0,85 | **?** | Urban Mining → leistbarer Wohnraum |
| **K01** Mangroven | ? | 0,50 | 0,50 | 0,92 | **?** | Küstenschutz Globaler Süden; Fischerei-Einkommen |
| **K02** Seegras | ? | 0,00 | ? | 0,90 | **?** | Maritime Kinderstuben → Ernährungssouveränität |
| **K03** Kelp | ? | ? | ? | 0,88 | **?** | Dezentrale Aquakultur-Jobs |
| **K04** Salzmarschen | ? | 0,00 | 0,50 | 0,90 | **?** | Hochwasserschutz Küsteninfrastruktur |
| **B11** Industrielle Transformation | ? | ? | 0,50 | **0,78** | **?** | ⚠️ Warnschwelle — Just-Transition-Auflage |
| **B12** Nachhaltige Biomasse | ? | ? | ? | **0,75** | **?** | ⚠️ Warnschwelle — FPIC + Anbauflächen-Ausschluss |
| **B13** Lokale On-Demand-Fertigung | ? | ? | 0,50 | 0,92 | **?** | Demokratisiert Produktionsmittel |

**Domain-Ø SEC-J:** für alle Domänen nicht berechenbar (bis v1.18: B 0,884 · C 0,90 · D 0,894 · I 0,913 · J 0,93 · K 0,913)

**Pending:** Einzelhebel-Werte innerhalb A/E/F/G/H (brauchen zuerst belegte S-, E- und C-Werte), F22/F27/G25/G26/G30/H33/E23 (AUTO_INTEGRATE Kategorien A/B), Communities C-2026-001/003/004/007/008

**Formel STANDARD:** `SEC-J(m) = 0,30·S + 0,25·E + 0,30·C + 0,15·J` (PS-U 2.0, für normale Maßnahmen-Audits)
**Formel JUSTICE:** `SEC-J(m, justice) = 0,25·S + 0,15·E + 0,20·C + 0,40·J` (PS-U 2.0, für Gerechtigkeits-fokussierte Audits, z.B. E21)
**J-Veto:** J<0,50 → SEC-J=null · **J-Flag SOZIALE INKONSISTENZ:** J<0,40 → Pflicht-Hinweis · **Warnschwelle:** J<0,80 → Implementierungs-Auflagen
**Quelle (autoritativ):** `canon/de/06_framework_extensions_v2.0_SECJ.md` (PS-U 2.0 Extension)
**Daten-SSoT:** `canon/data/impact_master.yaml` v2.18 TEIL 6.5 + `studies/AI_AUDIT_2026-05-28/PF_SEC-J_NACHRUESTUNG_2026-05-28.md`
**Deprecated:** `canon/de/SECJ_SPEC_v1.0.md` (alte Single-Formel 0,40·S + 0,25·E + 0,15·C + 0,20·J)

---

## Cross-References

- **Band 4 v4.2 (Detail-Beschreibungen):** `canon/de/04_Band4_Anwendungen_v4.2.md`
- **YAML CO2 SSOT:** `canon/data/co2_master.yaml`
- **MASTER_INDEX (Übersichts-Tabelle):** `08_INDEX/MASTER_INDEX_ANWENDUNGEN.md` (Sync gegen diesen Katalog in Folge-Commit)
- **Community-Beschreibungen:** `canon/de/04_Band4_Community_Integrations.md`
- **Community-Registry (CSV):** `08_INDEX/community_registry.csv`
- **STUB-Files:** `Kreislauf-Auto/Konzept_Kreislauf-Auto.md`, `Kreislauf-LNF/STUB_I34_Kreislauf_LNF.md`, `Kreislauf-Gebaeude/STUB_J01_Kreislauf_Gebaeude.md`
- **Decision-Doc:** `01_STRATEGIE/DECISIONS/DEC_2026-05-09_hebel_set_canonical.md`

---

## Versions-History

**v1.42 (2026-12-27, Küsten-Hebel mit heutigen Verlustraten):**
- K01 Mangroven -0.16 → -0.07, K02 Seegras -0.13 → -0.05, K04 Salzmarschen -0.08 → -0.05. Domäne K -0.38 → -0.18, reduktion_hart -28.52 → -28.32. Hebel-Anzahl bleibt 61. Entscheidung: `canon/decisions/DEC_2026-12-27_kueste_verlustraten.md` (nach Yokas Merge-Regel vom 2026-12-21)

**v1.41 (2026-12-27, Küsten-Hebel):**
- K01 Mangroven -0.60 → -0.16, K02 Seegras -0.26 → -0.13, weil die bisherigen Flächen für die Wiederherstellung keine Quelle hatten. Domäne K -0.95 → -0.38, reduktion_hart -29.09 → -28.52. Die größere Wiederherstellung steht als Spanne in `canon/data/zu_pruefen.yaml`. Hebel-Anzahl bleibt 61. Entscheidung: `canon/decisions/DEC_2026-12-27_kuesten_hebel.md` (nach Yokas Merge-Regel vom 2026-12-21)

**v1.40 (2026-12-27, I33 und Moor-Gase):**
- I33 -0.60 → -0.48 (Überschneidung mit I39 abgezogen). Domäne I -2.47 → -2.35, reduktion_hart -29.21 → -29.09. Gase aus wiedervernässten Mooren (D21) in den Gas-Schichten. Hebel-Anzahl bleibt 61. Entscheidung: `canon/decisions/DEC_2026-12-27_i33_d21_bereinigung.md` (nach Yokas Merge-Regel vom 2026-12-21)

**v1.39 (2026-12-27, B13 Potenzialrechnung):**
- B13 bleibt `?` und zählt in keiner Summe. Die Prognose in `canon/data/zu_pruefen.yaml` umfasst jetzt auch weniger Überproduktion und längere Nutzung: 0 bis -0.19 Gt (vorher 0 bis -0.04, nur Transport). Entscheidung: `canon/decisions/DEC_2026-12-27_b13_potenzial.md` (Merge-Regel Yoka 2026-12-21)

**v1.38 (2026-12-26, Speicher, Smart Grids, Dezentral):**
- C12 -2.1, C13 -1.8, C14 -1.2 → 0.0. Sie ermöglichen C11 und waren schon voll verrechnet. Keine Summe geändert, Hebel-Anzahl bleibt 61. Neu auf „zu prüfen“: Ersatz von Dieselgeneratoren. Entscheidung: `canon/decisions/DEC_2026-12-26_c12_c14_ermoeglicher.md` (nach Yokas Merge-Regel vom 2026-12-21)

**v1.37 (2026-12-26, Agroforst):**
- D14 -0.439 → -0.8 (IPCC AR6 WGIII Kap. 7, Acker und Weide). Domäne D -7.25 → -7.61, reduktion_hart -28.85 → -29.21. Hebel-Anzahl bleibt 61. Entscheidung: `canon/decisions/DEC_2026-12-26_d14_agroforst.md` (nach Yokas Merge-Regel vom 2026-12-21)

**v1.36 (2026-12-23, Wald und Biokohle):**
- D16 -3.368 → -2.3 (Wald 1.2 + Biochar 1.1 statt 3.037 + 0.331). Domäne D -8.32 → -7.25, reduktion_hart -29.92 → -28.85. Hebel-Anzahl bleibt 61. Entscheidung: `canon/decisions/DEC_2026-12-23_d16_wald_biokohle.md` (nach Yokas Merge-Regel vom 2026-12-21)

**v1.35 (2026-12-23, Kältemittel):**
- Neu: B15 Kältemittelwende 0.0 (kein Zusatz in der CO₂-Schicht, Wirkung in der F-Gas-Schicht -1.2). Keine Summe geändert. Hebel-Anzahl 60 → 61. SEC-J nicht bewertet. Entscheidung: `canon/decisions/DEC_2026-12-23_b15_kaeltemittelwende.md` (nach Yokas Merge-Regel vom 2026-12-21)

**v1.34 (2026-12-23, Regenerative Landwirtschaft):**
- D15 -4.0 → -0.372 (Zwischenfrüchte, Griscom et al. 2017 SI Tab. S4). Zählt jetzt zusätzlich zu D16. Domäne D -7.95 → -8.32, reduktion_hart -29.55 → -29.92. Hebel-Anzahl bleibt 60. Neu auf „zu prüfen“: weiterer Bodenaufbau auf Acker und Weide. Entscheidung: `canon/decisions/DEC_2026-12-23_d15_regenerative_landwirtschaft.md` (nach Yokas Merge-Regel vom 2026-12-21)

**v1.33 (2026-12-23, Luftverkehr):**
- Neu: I43 Effizienter Luftverkehr -0.12 (untere Grenze IPCC AR6 WGIII Kap. 12 SM, ohne Biokraftstoffe). Domäne I -2.35 → -2.47, reduktion_hart -29.43 → -29.55. Hebel-Anzahl 59 → 60. SEC-J nicht bewertet. Neu auf „zu prüfen“: weniger fliegen, Kondensstreifen vermeiden, E-Kerosin. Entscheidung: `canon/decisions/DEC_2026-12-23_i43_luftverkehr.md` (nach Yokas Merge-Regel vom 2026-12-21)

**v1.32 (2026-12-23, Schifffahrt):**
- Neu: I42 Effiziente Schifffahrt -0.25 (IPCC AR6 WGIII Kap. 12 SM, ohne Biokraftstoffe, auf Ausstoß 2024). Domäne I -2.10 → -2.35, reduktion_hart -29.18 → -29.43. Hebel-Anzahl 58 → 59. SEC-J nicht bewertet. B13 On-Demand-Fertigung bleibt „zu prüfen“. Entscheidung: `canon/decisions/DEC_2026-12-23_i42_schifffahrt.md` (Yoka)

**v1.31 (2026-12-22, Energieeffizienz Industrie):**
- Neu: B14 Energieeffizienz Industrie -0.94 (IPCC AR6 WGIII Tab. 12.3, ohne Überschneidung mit B07). Domäne B -5.5 → -6.44, reduktion_hart -28.24 → -29.18. Hebel-Anzahl 57 → 58. SEC-J nicht bewertet. C-2026-007 (Energie-Effizienz als Querschnittsprinzip) bleibt bei 0.0. Entscheidung: `canon/decisions/DEC_2026-12-22_b14_industrie_effizienz.md` (Yoka)

**v1.30 (2026-12-22, Elektroautos):**
- Neu: I41 Elektroautos -0.40 (IPCC AR6 WGIII Tab. 12.3, ohne Überschneidung mit I39 und I33). Domäne I -1.70 → -2.10, reduktion_hart -27.84 → -28.24. Hebel-Anzahl 56 → 57. SEC-J nicht bewertet. Entscheidung: `canon/decisions/DEC_2026-12-22_i41_elektroautos.md` (Yoka)

**v1.29 (2026-12-22, B08, B13, I33):**
- B08 -1.5 → `?`, B13 -0.3 → `?`, I33 -1.0 → -0.6. Domäne B -7.3 → -5.5, Domäne I -2.10 → -1.70, reduktion_hart -30.04 → -27.84. Hebel-Anzahl (56) und SEC-J unverändert. Entscheidung: `canon/decisions/DEC_2026-12-22_b08_b13_i33.md` (Yoka)

**v1.28 (2026-12-22, B12 nicht belegt):**
- B12 Nachhaltige Biomasse -2.5 → `?`, nicht addiert. Domäne B -9.8 → -7.3, reduktion_hart -32.54 → -30.04. Hebel-Anzahl (56) und SEC-J unverändert. Entscheidung: `canon/decisions/DEC_2026-12-22_b12_biomasse.md` (Yoka)

**v1.27 (2026-12-22, belegte Hebel und Prognosezeile):**
- Neu: C15 Gebäudebetrieb -0.70, I39 Umstieg auf ÖPNV und Rad -0.70, I40 Effizienz Lkw und Bus -0.40 (IPCC AR6 WGIII Kap. 12), D14 Agroforst -0.439 (Griscom et al. 2017), D22 Ernährungswandel 0.0. reduktion_hart -30.30 → -32.54. Hebel-Anzahl 51 → 56. SEC-J unverändert, die neuen Hebel sind nicht bewertet. Unbelegte Hebel getrennt in `canon/data/zu_pruefen.yaml`. Entscheidung: `canon/decisions/DEC_2026-12-22_belegte_hebel_aufnahme.md` (Yoka)

**v1.26 (2026-12-21, Moorschutz und Wiedervernässung):**
- Neuer Hebel D21 Moorschutz und Wiedervernässung -1.072 Gt/yr (yaml-only, Griscom et al. 2017, SI Tab. S4: Avoided Peatland Impacts 0.678 + Peatland Restoration 0.394, kosteneffizient, 2030). D16 -3.762 → -3.368 (Moor-Wiederherstellung nach D21). reduktion_hart -29.62 → -30.30. Hebel-Anzahl 50 → 51. SEC-J unverändert, D21 nicht berechenbar (S nicht belegt, PS-U-Report `studies/AUTO_INTEGRATE_AUDIT_2026-12-21/PS_U_REPORT_D20_D21_2026-12-21.md`). Entscheidung: `canon/decisions/DEC_2026-12-21_moorschutz_d21.md` (Yoka, Option b)

**v1.25 (2026-12-21, Strom-Deckel C11):**
- C11 Erneuerbare -15.0 → -11.04 = 80 % (Band 4: Erneuerbare 20 % → 80 %) × 13,8 Gt CO₂ aus Stromerzeugung 2024 (IEA Electricity 2025). Vorher lag C11 allein über dem ganzen Stromsektor. Domäne C -12.3 → -11.04; reduktion_hart -30.88 → -29.62. Hebel-Anzahl, S, E, C, J und SEC-J unverändert. `canon/decisions/DEC_2026-12-21_c11_strom_deckel.md`

**v1.24 (2026-12-21, Entwaldungsstopp und D16-Herleitung):**
- Neuer Hebel D20 Entwaldungsstopp -2.897 Gt/yr (yaml-only, Griscom et al. 2017, SI Tab. S4, Avoided Forest Conversion, kosteneffizient, 2030). D16 -5.0 → -3.762 aus denselben Tabellen (Wiederbewaldung, Biochar, Moor-Wiederherstellung). reduktion_hart -29.22 → -30.88. Hebel-Anzahl 49 → 50. SEC-J unverändert, D20 nicht bewertet. Entscheidung: `canon/decisions/DEC_2026-12-21_entwaldungsstopp_d16.md`

**v1.23 (2026-12-21, weitere CO₂-Posten):**
- B07 -23.0 → -3.7 (Ellen MacArthur Foundation 2019, Materialteil), Domäne B -14.6 → -9.8 (B09 indirekt, B10 in B07 und in der CH₄-Schicht). J01, I34 und C-2026-008 nicht belegt (`?`), nicht addiert. Weiche Vermeidung -28.5 gestrichen. reduktion_hart -40.32 → -29.22. Hebel-Anzahl und SEC-J unverändert. Entscheidung: `canon/decisions/DEC_2026-12-21_co2_posten_vorschlag.md`

**v1.22 (2026-12-20, indirekte Domänen nicht addiert, D17 berichtigt):**
- A, E, F, G und H (zusammen -13.2 Gt/yr) behalten ihre Werte, zählen aber nicht mehr in reduktion_hart. D17 Hanf -2.8 → -0.12, vorläufig, nur aus der Zusammenfassung belegt. reduktion_hart -56.20 → -40.32. Übrige Einzelwerte, Hebel-Anzahl und SEC-J unverändert. Entscheidung: `canon/decisions/DEC_2026-12-20_d17_enabler_co2_vorschlag.md`

**v1.21 (2026-12-20, S und C nur mit Beleg):**
- S und C nach derselben Regel wie E: S bei 5, C bei 12 von 43 Hebeln belegt, sonst `?`. SEC-J nur noch für C11 (0,88 → 0,69); D16, K01, K02 und K04 entfallen. J, Hebel-Anzahl und CO₂-Werte unverändert. Entscheidung: `canon/decisions/DEC_2026-12-20_s_c_belege_pruefung.md`

**v1.20 (2026-12-20, K01/K02/K04 hergeleitet):**
- K01 -0.75 → -0.60, K02 -0.35 → -0.26, K04 -0.20 → -0.08 Gt/yr: Schutz plus Wiederherstellung, Raten aus Griscom et al. 2017. reduktion_hart -56.56 → -56.20. Hebel-Anzahl und SEC-J unverändert. Entscheidung: `canon/decisions/DEC_2026-12-20_k01_k02_k04_herleitung.md`

**v1.19 (2026-12-19, E-Methode und Neubewertung):**
- E ist ein Experten-Urteil auf einer festen Skala, nur mit Beleg (Entscheidung Yoka). Neu: C11 0,75 · D16 0,75 · K01 0,50 · K02 0,00 · K04 0,00. Alle übrigen Hebel `?`.
- SEC-J nur noch für C11 0,88 · D16 0,85 · K01 0,83 · K02 0,70 · K04 0,69. Domain-Ø und Gesamt-Ø nicht berechenbar (vorher 0,90). S, C, J und CO₂-Werte unverändert. `canon/decisions/DEC_2026-12-19_E_methode.md`

**v1.18 (2026-12-19, F25/F26 und Belegprüfung E):**
- F26 „10x Leverage“ und F25 „Licensing-Costs -€100 Mrd“ in Band 4 (DE und EN) gestrichen, Vergleichswerte mit Quelle ergänzt. Scores unverändert.
- E-Werte der übrigen 35 Hebel auf Belege geprüft, Vorschlag in `canon/decisions/DEC_2026-12-19_e_werte_pruefung.md` (nicht entschieden).

**v1.17 (2026-12-19, D19/K03-Flächenrechnung):**
- D19 -0.3 → -0.0003 und K03 -0.20 → -0.01 Gt/yr, gerechnet aus Fläche × Ertrag in Band 4. reduktion_hart -57.05 → -56.56. Hebel-Anzahl und SEC-J unverändert. Entscheidung: `canon/decisions/DEC_2026-12-19_d19_k03_flaechenrechnung.md`

**v1.16 (2026-12-18, E-Werte ohne Beleg):**
- E-Wert von E20, E21, F23, F24, F25, G27, H31 und H32 auf `?` gesetzt. Domain-Ø SEC-J für E, F, G und H nicht berechenbar. Gesamt-Ø SEC-J bleibt 0,90, Basis jetzt 25 individuell + 1 Batch. Entscheidung: `canon/decisions/DEC_2026-12-18_roi_belege_e_werte.md`.

**v1.15 (2026-12-18, ROI-Angaben):**
- Unbelegte ROI-Faktoren in Band 4 §2 (DE und EN) gestrichen und als Hypothesen formuliert: E20, F23, F24, G27, H32 (je 10x), F25 (50x), H31 (100x). Vergleichswerte mit Quelle, wo vorhanden. Scores unverändert; Vorschlag zum E-Wert: `canon/decisions/DEC_2026-12-18_roi_belege_e_werte.md`.

**v1.14 (2026-12-18, Querschnitts-Auflage Just Transition):**
- Neue hebelübergreifende Auflage in `impact_master.yaml` v2.12 (`implementation_constraints.QUERSCHNITT_just_transition`) und Band 4 E21 Sektion 9 (DE und EN): vier Pflichtbausteine, sieben Sektoren, unabhängig vom J-Wert. Entscheidung: `canon/decisions/DEC_2026-12-18_just_transition_querschnitt.md`.
- E21-Fallbeispiele mit Quellen versehen und entschärft; Job-Bilanz belegt (IEA 2022), 10x ROI gestrichen, Zielwert Wiederbeschäftigung über 60 % nach 18 Monaten. Hebel-Anzahl (49), CO₂-Werte und SEC-J-Werte unverändert.

**v1.13 (2026-10-14, D18-Drift-Resolution):**
- D18-Zeile: Tag `ernaehrung` → `urbane_landwirtschaft`, YAML-Wert −1.6 → −0.05 (band4-canonical); Drift-Item #4 ergänzt.
- Aggregate: reduktion_hart −58.6 → −57.05; n_yaml_quantified 36 → 41 (abgeleitet). Hebel-Anzahl (49) unverändert.

**v1.12 (2026-05-30, Konsistenz/Doku):**
- ✅ **YAML-Tag-Drift-Dokumentation nachgezogen** (Drift-Items #1/#3): die Tag-Renames waren in `co2_master.yaml` bereits v1.3 (2026-05-28) vollzogen (A03–A06, E20, E21, F23 → Band-4-konforme Tags), aber HEBEL_KATALOG (Tag-Spalten + Drift-Items) und Bilanz-§8.2 trugen weiter „⚠️ YAML-Tag-Drift". Tag-Spalten Domain A/E/F + Drift-Items #1/#3 auf RESOLVED gebracht. **Total-neutral** (Domain-Totals A −8.2 / E −1.8 / F −2.1 unverändert; reduktion_hart −58.6 unberührt).
- **Einziger Rest:** F23/F24 Wert-Ownership (−0.9) — Default konservativ F23 (quantifizierter band4-canonical Hebel; F24 unquantifiziert); User-Verifikation offen, total-neutral.
- Bilanz-Studie §8.2 + LIMITATIONS #16 + RESPONSE_TO_REVIEWERS_PREP entsprechend reconciled (Befund: §8.2-„Bereinigung steht aus" war stale gegen den echten Datenstand).

**v1.11 (2026-05-30, Konsistenz):**
- ✅ **Band-4-SEC-NACHWEIS ↔ impact_master synchronisiert** für die 6 band4-canonical Hebel, die noch veraltete 3-Achsen-`SEC-Score:`-Zeilen trugen: **B13, I33, K01, K02, K03, K04**. Alte Zeile → kanonische `SEC-J-Score:`-Zeile mit den autoritativen PS-U-2.0-Werten (PR #13); fehlende `Just:`-Bullets ergänzt (Inhalt aus vorhandener Wirkungs-/Cross-Ref-Substanz, nichts erfunden). I33: deprecatete Formel `0,5·S+0,3·E+0,2·C` und Wert 0,95 entfernt → SEC-J **0,93** (SSoT-konform; Header trug bereits 0,93).
- Probatio Consistentia CHECK 4: Band-4-Tupel 14 → **20**; only-in-YAML 11 → **5**. Die verbleibenden 5 (**B11, B12** yaml-only; **I34** stub; **I35, I36** AUTO_INTEGRATE) sind **erwartet nur-in-YAML** — sie haben (noch) keine Band-4-Sektion; Band-4-Aufnahme = v4.3-Task (Drift-Items #4, #6). Kein offener Sync-Bedarf.
- Adressiert Drift-Item #15 (Band-4-§2-SEC-NACHWEIS-Updates) für die band4-canonical-Teilmenge.

**v1.10 (2026-05-29 abends, Promotion):**
- ✅ **J01 Kreislauf-Gebäude Promotion STUB → band4-canonical** (Drift-Item #20): Vollkonzept in Band 4 v4.2 KAPITEL 10c mit 13-Sektionen-Format. Fünf modulare Bausteine inkl. Hempcrete, Hanfbast-Bewehrung (BasEcoCrete), Hanffaser-Dämmung, Embodied-Carbon-Limit und Material-Pässe. SEC-J 0,93 aus PR #13. Aggregate: n_band4_canonical 37 → 38; n_stub 2 → 1; §11.4 "J STUB Konstruktion" → "J band4-canonical Konstruktion v1.5". Hanf-Recherche aus PR #14 als Quelle für die hanfbasierten Bausteine in J01.

**v1.9 (2026-05-29 mittags, korrigierend):**
- ✅ **B11 Definitions-Korrektur** (Drift-Item #19): Hanf-Bio-Reduktionsmittel-Spur wiederhergestellt nach User-Hinweis. Industrie-Best-Practice dokumentiert (Char Tech, ArcelorMittal, thyssenkrupp). Erwartete SEC-J-Anhebung auf ~0,91; Warnschwelle entfällt für Pfad A.
- impact_master.yaml v2.4 → v2.5 mit B11 `pending_re_audit` + Korrektur-Begründung
- Bonus-Befund: J01 Kreislauf-Gebäude STUB sollte Hanfbast-Bewehrung + Hempcrete + Hanffaser-Dämmung als konkrete Bausteine erhalten

**v1.8 (2026-05-29 mittags):**
- ✅ **PF-Batch-Audit Rest-Hebel I/J/K/B** (Drift-Item #18): 6. konvergenter externer Audit nach Gem-Knowledge-Update. SEC-J für 12 Hebel kalkuliert (I33–I36, J01, K01–K04, B11–B13).
- impact_master.yaml v2.3 → v2.4: individual_calculated 13 → 25 Hebel
- 2 neue Warnschwellen J<0.80: B11 (Just-Transition) + B12 (FPIC) mit Auflagen in implementation_constraints
- HEBEL_KATALOG SEC-J-Master-Übersicht erweitert um Domain I/J/K + vervollständigte Domain B (jetzt alle 7 Hebel individuell)
- Domain-Ø-J neu: I 0,913 · J 0,93 · K 0,913 · B 0,884 (volle 7 Hebel)
- Gesamt-Ø SEC-J: 0,91 → 0,90 (durch 12 neue Werte, B11 0,86 + B12 0,83 ziehen leicht nach unten)
- Pending-Liste reduziert auf A/E/F/G/H-Einzelhebel + AUTO_INTEGRATE-Kategorien + Communities
- Band 4 Header für 6 voll-band4-canonical Hebel umgestellt (B13, I33, K01-K04)

**v1.7 (2026-05-28, spät-Nacht):**
- ✅ **Spec-Konflikt SECJ_SPEC v1.0 vs PS-U 2.0 aufgelöst** (Drift-Item #16): SECJ_SPEC_v1.0.md als DEPRECATED markiert; `06_framework_extensions_v2.0_SECJ.md` ist autoritativ
- impact_master.yaml v2.2 → v2.3 mit korrektem Spec-Verweis + formula_standard + formula_justice
- PR #6/#7-Werte verifiziert als methodisch korrekt nach PS-U 2.0 STANDARD-Modus
- Hinweis in SEC-J-Master-Übersicht: Formeln beide dokumentiert, Modi klar getrennt

**v1.6 (2026-05-28, spät-Nacht):**
- ✅ **PS-U 2.0 SEC-J-Nachrüstung des kompletten Kanons** (Drift-Item #15): User-PF-Sitzung hat die architektonische Lücke (Band 4 v4.2 SEC-only, kein J) geschlossen. 13 Hebel individuell kalkuliert (Domains B/C/D), 5 Domains batch-bewertet (A/E/F/G/H). Werte zentralisiert in `canon/data/impact_master.yaml` v2.2 TEIL 6.5 sec_j_scores.
- Neue SEC-J-Master-Übersichtstabelle in diesem Dokument
- Gesamt-Ø SEC-J = 0,91; kein J<0,50-Veto; B09 J=0,72 + C12 J=0,82 als Warnschwellen mit Implementierungs-Auflagen dokumentiert
- ChatGPT-Außenleser-Audit-Befund "SEC vs SEC-J historische Trennung" damit adressiert

**v1.5 (2026-05-28, spät):**
- ✅ **Drift-Resolution B09/B10** (Drift-Item #2): YAML-Tags `wasserstoff/ccs` → `materialfluss_steuerung/abfall_zu_ressource` mit band4-konformen Werten (B09 -0.5, B10 -2.0). H2/CCS-Werte als zukünftige separate Hebel zurückgestellt
- ✅ **D19 Algen-Bioraffinerie Promotion** Kategorie B → A: vollintegriert als 5. Hebel der D-Domain in Band 4 v4.2 §5 (8-Sektionen-Format, SEC 0.83, CO₂ -0.3 Gt). D-bleibt-Entscheidung (kategoriell anders als K)
- ✅ **K01-K04 Promotion stub→band4-canonical** (Drift-Item #12): Vollkonzepte in Band 4 v4.2 KAPITEL 10b (Mangroven/Seegras/Kelp/Salzmarschen mit 8-Sektionen-Format + Pilot-Projekt-Register)
- Aggregate Änderungen: n_band4_canonical 32 → 37 (+D19 +K01-K04); n_stub 6 → 2 (nur I34, J01); n_total 48 → 49; reduktion_hart -59.8 → -58.6 (B09/B10 +1.5 weniger Reduktion + D19 -0.3 mehr); Domain B Total -16.1 → -14.6; Domain D Total -9.4 → -9.7
- Drift-Items #2 + #12 als RESOLVED markiert

**v1.4 (2026-05-28, abends):**
- Domain K Marine & Küste neu angelegt mit 4 Stub-Hebeln (K01 Mangroven, K02 Seegras, K03 Kelp, K04 Salzmarschen) — systematische Erweiterung um Blue-Carbon-Senken-Ökosysteme
- Domain-Total konservativ -0.9 bis -2.1 Gt/yr; Reserve-Potenzial bis -2 bis -3 Gt/yr mit D19 Algen-Bioraffinerie
- Aggregate: n_stub 2→6, n_total 44→48, n_domains 10→11 (A–K)
- Zwei neue Drift-Items: #12 Domain K angelegt, STUB-File-Anlage ausstehend; #13 PF-Report v1.0.1 externe Methodik-Prüfung mit Verdict TEILBESTANDEN
- Quelle: Bilanz-Studie v1.2 §11 (Ozean-Wechselwirkung) hat Blue-Carbon-Hebel-Klasse als systemische Lücke identifiziert; User-Entscheidung 2026-05-28 zur Domain-K-Einrichtung

**v1.3 (2026-05-28):**
- I33 KREISLAUF-AUTO als band4-canonical promoted (Kapitel 10 Domäne I in Band 4 v4.2 neu eingefügt mit 13 Sektionen)
- Domain-I-Stand: I33 band4-canonical + I34 stub (war zuvor: beide stub)
- Aggregate: n_band4_canonical 31→32, n_stub 3→2 (n_total bleibt 44)
- Kapitel-Umnummerierung Band 4: alte 10/11/12 (Integration/Cross-Refs/Fallbeispiele-Index) → 11/12/13
- Zwei neue Drift-Items (10: I33-Promotion + YAML-Eintrag ausstehend; 11: Umnummerierung mit Backup-Hinweis)
- Workflow-Memorien etabliert: `feedback_hemp_cascade_priority` (Hanf wegen Kaskaden, nicht Material-Eigenschaft), `feedback_provolution_not_status_quo` (Großserien-Status kein Hebel-Kriterium)
- Korrekturen im I33-Konzept: Modularität statt physikalischer Zwingung; Tempolimit/Vmax mit vier eigenständigen Begründungen
- Quelle: Wissenschaftliche Begutachtung im Konzept-Workflow 2026-05-28 (Motorsport-Recherche: Bcomp/F1/Super Formula/F3rst/Ycom-FIA-Crash-Box; UBA-Tempolimit-Studie 2024)

**v1.2 (2026-05-27):**
- D17 Sektion 10 ergänzt: D17b Anbau-Strategie-Differenzierung (Faser-/Regen-/Phyto-Gleis)
- Drift-Item 9 hinzugefügt
- Quelle: Wissenschaftliche Klärung im Lesefassungs-Workflow 2026-05-27 (User-Frage "Zwei Gleise", verfeinert zu Drei-Gleis-Modell)

**v1.1 (2026-05-27):**
- B13 LOKALE ON-DEMAND-FERTIGUNG als neuer band4-canonical Hebel hinzugefügt (Domain B: 6→7 Hebel)
- D17a Mehrfachernte als Sub-Notiz innerhalb D17-Eintrag dokumentiert (kein eigener Hebel)
- n_band4_canonical: 30→31, n_total_kanonisch: 43→44
- 2 neue Drift-Items (B13 YAML-Eintrag ausstehend; D17a-Status)
- Quelle: Lesbare-Form-Erzählarbeit `12_LESBARE_FORM/00_Der_Kern.md`; Perplexity-Dialog 2026-05-27
- Workflow-Prinzip "Kanon vor Lesefassung" etabliert (Memory-Eintrag)

**v1.0 (2026-05-09):**
- Initial Release
- Konsoliert SET-Drift zwischen Band 4 / YAML / MASTER_INDEX
- Erstellt in Phase 6D-D.4 als Resolution von G4-Block
- 43 Hebel-Einträge: 30 band4-canonical + 3 stub + 5 yaml-only + 5 community-integration
- 6 Drift-Items für Phase 6E dokumentiert
