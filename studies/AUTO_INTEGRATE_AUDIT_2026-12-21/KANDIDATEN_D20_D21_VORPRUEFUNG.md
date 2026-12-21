# AUTO-INTEGRATE Kandidaten-Vorprüfung — D20 Stopp der Entwaldung & D21 Moor-Erhalt/Wiedervernässung

> **Hinweis (2026-12-21, nach PR 97 angeglichen):** Diese Vorprüfung entstand vor PR 97 (main `1622edc`). Dort hieß Entwaldung D21 und Moor D20. Seit PR 97 ist **D20 = Entwaldungsstopp** im Kanon (−2,897 Gt, Griscom et al. 2017). Die Nummern in dieser Datei sind deshalb getauscht: **D20 = Entwaldung, D21 = Moor**. Sonst ist der Text unverändert. Was seit PR 97 nicht mehr stimmt:
> - Entwaldung ist kein Kandidat mehr, sondern steht als D20 (`yaml-only`) im Kanon. Der Entwurfswert −3,0 Gt unten ist überholt.
> - D16 ist nicht mehr „mineralische Böden“: Seit PR 97 enthält D16 die Moor-Wiedervernässung mit 0,394 Gt (Griscom, Peatland Restoration). Die Abgrenzung in §3 C gilt so nicht mehr.
> - Leifeld & Menichetti 2018 erschien in *Nature Communications* 9, 1071 (doi 10.1038/s41467-018-03406-6), nicht in *Nature Geoscience*.
> - Die volle Prüfung steht in `PS_U_REPORT_D20_D21_2026-12-21.md` daneben.

**Datum:** 2026-12-21
**Vorprüfung:** Hermes (externer Review-Session) — **KEIN PS-U-2.0-Vollaudit**
**Anlass:** (1) Externer Review „Durchgefallene Inhalte" (`/opt/data/REVIEW_HEBEL_MIGRATION_2026-12-21.md`); (2) Einwand aus der OpenAlex-Hebel-Recherche, Entwaldungs-Stopp und Moor-Erhalt seien „nicht berücksichtigt".
**Empfohlene Kategorie:** **B** (vielversprechend, Daten offen) gemäß [`canon/LEVER_SELECTION.md`](../../canon/LEVER_SELECTION.md) §5 — K1 weitgehend belegt, K2/K3 brauchen PS-U-Vollaudit
**Status:** EINGEREICHT ZUR SICHTUNG — Kanonrevision nur nach manueller Bestätigung durch Yoka (Systemstabilisierungs-Regel S4)

---

## 1. Provenienz (warum die Kandidaten „alt" sind, nicht neu)

| Beleg | Datum | Inhalt |
|---|---|---|
| Chat-Archiv, conversation `6912e1d1-bc84-8328-833f-c358844a922a` („Video Schlagkraft Analyse"), msg 144 | 2025-11-11 13:58 | Erste formale Hebelliste (Exec-Summary der Gutachteranfrage), Punkt 7: „**Wiederbewaldung, Moor- und Meeren-Renaturierung.**" |
| Lesefassung K7, Z. 41 | 2026-07-01 | „… der Wiederbewaldung und der Renaturierung von Mooren und Meeren." |
| Lesefassung K13, Z. 39/47 | 2026-07-01 | „… die Renaturierung von Mooren und Meeren …"; „**die Entwaldung endet**, und der Boden wird selbst zur Senke." |
| Legacy-Canon + aktueller Kanon v2.4 | 2026 | Moor: keine Treffer (Legacy) bzw. nur Küsten-Salzmarschen K04; Entwaldung: nur D19-Nebenwirkung („reduziert Entwaldungsdruck"). |

**Befund:** Migrationsverlust beim Übergang Chat → Kanon 2026. Die Kandidaten sind Rekonstruktion des Ursprungsbestands, keine neue Idee — das gehört in `LIMITATIONS.md` (Migrationsverlust 2025→2026, mit Chat-Beleg), sobald Yoka die Aufnahme bestätigt.

---

## 2. Kandidat D20 — STOPP DER ENTWALDUNG (Waldverlust-Null)

**YAML-Tag (Vorschlag):** `entwaldungs_stopp` · **Domäne:** D · **Status (Vorschlag):** `yaml-only` bis PS-U + Band-4-Sektion

### K1 — Technisch/systemisch realisierbar ✅ (weitgehend belegt)
- **Brasilien/Amazonas 2004–2012:** Entwaldungsrate ≈ −80 % durch Monitoring (PRODES/DETER), Schutzgebiete, Lieferketten-Moratorien — größter real belegter Einzelfall.
- **Costa Rica:** Payments for Environmental Services seit 1997; Waldbestand von ~21 % (1987) auf >50 % der Landesfläche erholt.
- **EU-Entwaldungsverordnung (EUDR, 2023/1115):** Lieferketten-Sorgfaltspflicht für Soja, Rind, Holz, Kakao, Kaffee, Palmöl — seit Ende 2025 in Anwendung; reguliert Nachfrage, nicht Anbau.
- **Misserfolgs-Fall (Band-4-Konvention, §6):** Indonesien-Moratorium (2011): Wirksam begrenzt durch Leakage (Torfbrand-Boom in nicht erfassten Konzessionen) und schwache Durchsetzung — zeigt: Moratorium ≠ Umsetzung, Enforcement + Leakage-Abdeckung sind die kritischen Bausteine.

### K2 — SEC-J-tragfähig ⚠️ (PS-U-Vollaudit ausstehend)
- **S (Vorabschätzung, WIRD VOLLBERECHNET):** Landnutzungs-CO₂ 4,2 Gt/Jahr (Global Carbon Budget 2024 — in Lesefassung K7 bereits als Basis dokumentiert). Vermeidungs-Potenzial aus Literatur ~2–4 Gt CO₂/Jahr (Griscom et al. 2017, Natural Climate Solutions). **Entwurfswert YAML: −3,0 Gt/Jahr** — MARKIERT ALS UNGELEITET, bis PS-U.
- **E:** Vermeidung ist kostengünstiger als jede Wiederherstellung; Carbon-Credit-Preise bodenbasiert €10–50/t (D16-Benchmark in `co2_master.yaml`).
- **C:** Abhängig von B12 (Biomasse-Warnschwelle J=0,75, FPIC-Auflage) und D15/D16/D17-Flächenansprüchen — siehe §4 Overlap.
- **J (kritischste Achse):** Verde-te-greifen-Risiko: Waldschutz kann indigene und kleinbäuerliche Landrechte beschränken („green grabbing"); EUDR-Bürokratie trifft Kleinerzeuger. Vermutlich analog **B12 Warnschwelle (J<0,80 mit dokumentierter FPIC/Landrechts-Auflage)** statt Vollscore. Ps-U muss das explizit auflösen.

### K3 — Konsistenz-Konflikte
- **C-Konflikt mit D17/D15:** Freigesetzte Weideflächen (+420 Mha, `impact_master.yaml` land_use) sind teilweise genau die Flächen, deren Umwandlung D20 stoppt — Die Reihenfolge „Flächen freispielen durch Kreislauf, dann Schutz verankern" ist konsistent; simultane Interpretation doppelt zählt. → Overlap-Matrix-Eintrag nötig (§4).
- **K-Komplementarität:** K01–K04 (Marine/Küste) sind unberührt; D20 ist Land-Domain.

---

## 3. Kandidat D21 — MOOR-ERHALT & WIEDERVERNÄSSUNG

**YAML-Tag (Vorschlag):** `moor_schutz_wiedervernaessung` · **Domäne:** D · **Status (Vorschlag):** `yaml-only` bis PS-U + Band-4-Sektion

### K1 — Technisch/systemisch realisierbar ✅ (weitgehend belegt)
- **Größenordnung global:** Entwässerte Moore (~50 Mio ha) emittieren **~2 Gt CO₂e/Jahr** (Leifeld & Menichetti 2018; UNEP 2022; „The Peatland Breakthrough", Global Peatlands Initiative, Nov 2025) — ~4–5 % der anthropogenen Emissionen auf 0,3 % der Landfläche (Nature Communications 2020).
- **Pilote:** MoorFutures (Deutschland, erste Moor-Klimakredite weltweit), Paludikultur-Optionen (Schilf, Torfmoos-Farming), Wiedervernässungsprogramme NL/PL/BY; Nature Communications 2020 (Günther et al.): prompte Wiedervernässung reduziert die Erwärmung netto, trotz CH₄-Anstieg.
- **Wichtig (Methodik):** Wiedervernässung vermeidet primär Emissionen (Vermeidung, nicht Senke); wiedervernässte boreal/temperierte Moore senken sich mit ~0,4–1,3 t CO₂/ha/Jahr (IPCC 2014; Günther 2020). **Vermeidungs- und Senken-Anteil in der YAML-Herleitung strikt trennen** — sonst Drift-Risiko wie bei D18 (v1.7-Lektion: Wert ohne Herleitung).
- **Misserfolgs-Fall (§6):** Erhöhte CH₄-Emissionen bei flacher Wiedervernässung (eutexter Schilfstandorte) können den Netto-Effekt mindern — Wasserstand bis Oberfläche ist die Wirksamkeitsbedingung, nicht „Fläche nass".

### K2 — SEC-J-tragfähig ⚠️ (PS-U-Vollaudit ausstehend)
- **S (Vorabschätzung):** Vermeidungspotenzial ~2 Gt CO₂e/Jahr (Literaturkonsens, oben). **Entwurfswert YAML: −2,0 Gt/Jahr** — MARKIERT ALS UNGELEITET.
- **E:** Hohe Kosten-Effizienz (einmalige Baumaßnahme + Dauervertrag vs. dauerhafte Emission); Vergleichsanker D16 (€10–50/t).
- **C:** Muss gegen D16 abgegrenzt werden: **D16 = mineralische Böden (Humusaufbau, Aufforstung, Biochar); D21 = organische Böden (Torf, Emissions-Vermeidung)** — additiv, wenn die Abgrenzung in der overlap_matrix festgeschrieben wird (§4). K04 Salzmarschen sind Küsten-Habitat, kein Konflikt.
- **J:** Verlust von Grünland-Erträgen auf Moorstandorten trifft landwirtschaftliche Betriebe → Kompensation + Paludikultur-Übergang als Auflage dokumentieren (analog D16-J: Gelder dürfen nicht bei Agrarkonzernen landen, G27-Monitoring).

### K3 — Konsistenz-Konflikte
- **CH₄-Schicht:** Wiedervernässung erhöht CH₄ lokal — in `impact_master.yaml` (ch4_D_food_land, Schicht 2) ablegen oder als Netto-Note im CO₂-Wert führen; DEC-gestützt klären (Präzedenz: DEC_2026-10-14_overlap_matrix_ghg_point).
- **B12 Biomasse:** Paludikultur-Biomasse-Ernte liegt in B12-Radius → Querverweis, kein Doppel-Counting bei sauberer Zuordnung (D21 = Vermeidung; B12 = stoffliche Nutzung).

---

## 4. Overlap-Matrix (Entwurf, einpflegen erst nach Promotion)

```yaml
  D_land_protection:            # NEU — Gruppe für D21+D20 (beide kumulativ mit D15/D16 prüfen)
    group: [D20_entwaldungs_stopp, D21_moor_schutz_wiedervernaessung]
    absorber: D20_entwaldungs_stopp   # ENTWURF — zu klären im PS-U
    rule: "D20 vermeidet Umwandlungs-Emissionen (4,2-Gt-Block, GCB 2024); D21 vermeidet Torf-Oxidation (2-Gt-Block). D15/D16/D17 rechnen auf bereits freien/umgestellten Flächen — kumulative Anrechnung nur über Flächengleichheit (Mha-Abgleich gegen impact_master land_use.freed_land)."
    history: "2026-12-21 Kandidaten-Vorprüfung angelegt (Migration-Verlust 2025→2026, Review REVIEW_HEBEL_MIGRATION_2026-12-21.md)"
```

---

## 5. Paste-fertiger PS-U-Routing-Block (Vollaudit in Claude Code; historische Präzedenz: Gemini PS-U 2.0, I35 2026-05-28 — Gemini/Gems sind seither obsolet)

```
PS-U 2.0 · Provolution-Kandidaten SEC-J-Vollberechnung
Datum: 2026-12-21
Trigger: Kandidaten-Vorprüfung D21/D20 (studies/AUTO_INTEGRATE_AUDIT_2026-12-21/); Einwand OpenAlex-Hebel-Recherche (Entwaldung/Moore "nicht berücksichtigt") — bestätigt als Migrationsverlust, Beleg Review-Report 2026-12-21.

KONTEXT
Zwei Kandidaten der Domäne D (Ernährung & Landnutzung) sollen vollständig nach SEC-J bewertet werden:
D20 STOPP DER ENTWALDUNG (Waldverlust-Null) — vermeidete Umwandlungs-Emissionen aus dem 4,2-Gt-Landnutzungs-Block (GCB 2024); Literatur-Potenzial ~2–4 Gt/Jahr (Griscom 2017). J-Risiko: green grabbing / indigene Landrechte / EUDR-Kleinerzeuger-Bürde; vermutlich B12-artige Warnschwelle (J<0,80 mit FPIC-Auflage).
D21 MOOR-ERHALT & WIEDERVERNÄSSUNG — Vermeidung ~2 Gt CO2e/Jahr aus entwässerten Mooren (Leifeld & Menichetti 2018; UNEP 2022; Peatland Breakthrough Nov 2025); CH4-Caveat (Günther 2020), Wasserstand-bis-Oberfläche als Wirksamkeitsbedingung. Abgrenzung zu D16 (mineralische Böden) und K04 (Küsten-Salzmarschen).

AUFGABE
1. S/E/C/J einzeln mit Begründung, Aggregation nach Band 5 v3.1 (0,30·S + 0,25·E + 0,30·C + 0,15·J), J-Veto J<0,50 prüfen.
2. Overlap-Behandlung gegen D15/D16/D17/B12 mit Koeffizienten-Vorschlag (Präzedenz: overlap_matrix.yaml v1.1-D18-Resolution).
3. Promotion-Empfehlung: Kategorie B verbleibend vs. Kategorie A (Verdict ≥ 0,82), inkl. YAML-Wert-Herleitung (Vermeidungs- vs. Senken-Anteil getrennt) und J-Auflagen.
```

---

## 6. Offene Punkte / User-Entscheidungen (S4-Checkliste)

1. **ID-Vergabe:** D21/D20 (Vorschlag, Domäne D) — Alternative: Moor als K05? Verworfen, weil Domain K = „Marine & Küste" (Band 4 KAPITEL 10b); Binnen-Moore gehören kategorial zu Landnutzung.
2. **PS-U-Routing:** Block aus §5 in Claude Code ausführen (Gemini/Gems sind obsolet); Rückkanal hierher re-importieren (Präzedenz: I35 2026-05-28, damals noch Gemini).
3. **Nach Promotion:** Band-4-Sektionen (8-Sektionen-Format), co2_master.yaml, HEBEL_KATALOG v1.1 (inkl. Migration-Verlust-Note), LIMITATIONS.md-Eintrag, DEC-File.
4. **Lesefassung:** K13/K7-Aussagen bleiben konsistent — sie behaupten nichts, was die Kandidaten nicht tragen; ggf. Fußnote Baseline-Brücke 41,6 CO₂ ↔ 57,7 CO₂eq (separater Review-Befund 5).

## 7. Quellen

- Global Carbon Budget 2024 (Landnutzungs-CO₂ 4,2 Gt/Jahr; fossil 37,4) — in Lesefassung K7 bereits referenziert
- Leifeld & Menichetti 2018 (Nature Geoscience): entwässerte Moore ~2 Gt CO₂e/Jahr
- Günther et al. 2020 (Nature Communications): prompte Wiedervernässung, CH₄-Caveat
- UNEP 2022; Global Peatlands Initiative: „The Peatland Breakthrough" (Nov 2025)
- Griscom et al. 2017 (PNAS): Natural Climate Solutions, Avoided-Deforestation-Potenzial
- EU-Verordnung 2023/1115 (EUDR); Brasilien PRODES/DETER; Costa Rica PES; MoorFutures
- Chat-Archiv: 2025-11-11 (6912e1d1, msg 144); Review-Report 2026-12-21

---

*Kandidaten-Vorprüfung angelegt 2026-12-21 · Hermes-Session (externer Review-Auftrag) · Kategorie B-Einreichung, keine Kanonänderung ohne Yoka-Bestätigung*
