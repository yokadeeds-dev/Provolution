# Provolution

> **A scientific framework for systemic assessment of climate transformation measures, applying the Probatio-Systemica methodology (SEC-J principle) across eleven domains (A–K). A living document — current quantitative results are maintained in the CANON data files.**

> 📍 **Aktueller Stand, Werte-Glossar & Peer-Review-Status:** [`canon/STATUS.md`](canon/STATUS.md) — die einzige autoritative Quelle für gültige Methode, Kennzahlen und Dokument-Status. Bei Zahlen-Konflikten gewinnen `STATUS.md` + `canon/data/*.yaml`.
>
> **Status:** Preprint / living repository, bei *Earth System Governance* abgelehnt (Desk Rejection, 2026-06-22), derzeit nicht eingereicht. **Noch nicht extern peer-reviewed.** Alle Reduktions-Totale sind gescreente Potenziale unter Annahmen — keine Prognosen.
>
> 🛡️ **Stärkste Einwände — offen benannt und beantwortet:** [`canon/LIMITATIONS.md`](canon/LIMITATIONS.md) (Limitations & Anticipated Critiques). Antifragil: das System besitzt seine Angriffsfläche, statt sie zu verstecken.
>
> 🧭 **Gutachter:innen:** fachliche Lesereihenfolge in [`FOR_REVIEWERS.md`](FOR_REVIEWERS.md) (Reviewer-Einstieg, keine Laienfassung).

---

## Übersicht

**Provolution** ist die anwendungsbezogene Ebene eines wissenschaftlichen Frameworks zur Klimatransformation. Sie operationalisiert die zugrundeliegende Methodik **Probatio Systemica** auf das konkrete Problem der globalen Treibhausgas-Reduktion und bewertet einen Katalog von Hebeln über elf Domänen (A–K) hinweg.

**Probatio Systemica** ist ein neutrales, mathematisch fundiertes Framework zur systemischen Verifikation komplexer Maßnahmen. Es formalisiert das **SEC-J-Prinzip** (Sufficient, Efficient, Consistent, Just) mit einer formalen Veto-Bedingung bei J < 0.50 und stellt eine modulare Familie von Prüfprotokollen (PS-U, PV, PD, PI, PN, PP, PT) bereit. Die methodische Grundlage ist kulturunabhängig und nicht klimaspezifisch.

**Provolution** wendet dieses Framework auf Klimatransformation an und ergänzt es um das **Multi-Impact Assessment Framework v2.0** als operationelle Messebene über sechs Dimensionen (GHG, Environmental, Social, Energy, Governance, Pathways).

Provolution ist explizit als *living document* konzipiert: methodische Justierungen, neue Hebel-Integrationen und aktualisierte Score-Aggregationen sind die Regel, nicht die Ausnahme. Konkrete Kennzahlen sind in den CANON-Datendateien autoritativ versioniert.

---

## Zentrale Ergebnisse

- **Stand-Snapshot:** 56 Hebel über 11 Domänen (A–K), davon 38 band4-canonical · CO₂-Reduktion: **−16,1 Gt/Jahr** realistischer Netto-Erwartungswert (Monte-Carlo-Median, Szenario B) · **−30,04 Gt/Jahr** gescreentes Potenzial-Ceiling · alle Treibhausgase netto **−22,7 Gt CO₂eq/Jahr** (Szenario B) — alles *keine* Prognose; Werte-Glossar autoritativ in [`canon/STATUS.md`](canon/STATUS.md) §2
- Hebel über elf Domänen (A–K) SEC-J-bewertet
- Multi-Impact Framework v2.0 über sechs Impact-Dimensionen
- J-Veto bei J < 0.50 (Antifragility-begründet)
- Methodisch ausgerichtet an GHG Protocol und IPCC AR6 (angewandt, nicht formal zertifiziert)

Aktuelle quantitative Kennzahlen (Hebel-Anzahl, CO₂-Reduktionspotenzial, Domain-Aggregationen) sind versions-abhängig und werden in den CANON-Daten geführt: [`canon/data/co2_master.yaml`](canon/data/co2_master.yaml) und [`canon/data/impact_master.yaml`](canon/data/impact_master.yaml).

---

## Dokumentation

### CANON — Deutsche Originale

| Band | Titel | Pfad |
|------|-------|------|
| 1 | SEC-J-Kanon | [`canon/de/01_Band1_SEC_Kanon.md`](canon/de/01_Band1_SEC_Kanon.md) |
| 2 | Entscheidungskarte | [`canon/de/02_Entscheidungskarte.md`](canon/de/02_Entscheidungskarte.md) |
| 3 | Scientific Core | [`canon/de/03_Band3_Scientific_Core.md`](canon/de/03_Band3_Scientific_Core.md) |
| 4 | Anwendungen | [`canon/de/04_Band4_Anwendungen_v4.2.md`](canon/de/04_Band4_Anwendungen_v4.2.md) |
| 4 | Community Integrations | [`canon/de/04_Band4_Community_Integrations.md`](canon/de/04_Band4_Community_Integrations.md) |
| 5 | Governance & Score | [`canon/de/05_Band5_Steuerung_Score.md`](canon/de/05_Band5_Steuerung_Score.md) |

Weitere kanonische Texte: SEC-J-Spezifikation, Hebel-Katalog, Antifragility-Prinzip, PS-Familie-Übersicht, Probatio-Module (PV/PD/PI/PN/PP/PT) und Extensions e0/e11/e12/e13 — alle in [`canon/de/`](canon/de/).

### CANON — English Translations

| Volume | Title | Path |
|--------|-------|------|
| 0 | Executive Summary | [`canon/en/00_Executive_Summary_EN.md`](canon/en/00_Executive_Summary_EN.md) |
| 1 | SEC Canon | [`canon/en/01_Band1_SEC_Canon_EN.md`](canon/en/01_Band1_SEC_Canon_EN.md) |
| 2 | Decision Map | [`canon/en/02_Decision_Map_EN.md`](canon/en/02_Decision_Map_EN.md) |
| 3 | Scientific Core | [`canon/en/03_Scientific_Core_EN.md`](canon/en/03_Scientific_Core_EN.md) |
| 4 | Applications | [`canon/en/04_Band4_Applications_EN.md`](canon/en/04_Band4_Applications_EN.md) |
| 5 | Governance & Score | [`canon/en/05_Governance_Score_EN.md`](canon/en/05_Governance_Score_EN.md) |

Eine methodische Update-Notiz zur Migration vom dreiachsigen SEC- zum vierachsigen SEC-J-Framework liegt in [`canon/en/CORRIGENDUM_2026-04-27.md`](canon/en/CORRIGENDUM_2026-04-27.md).

### Daten & Methodik

- CO₂-Masterdaten: [`canon/data/co2_master.yaml`](canon/data/co2_master.yaml)
- Multi-Impact-Masterdaten: [`canon/data/impact_master.yaml`](canon/data/impact_master.yaml)
- CO₂-Bilanz-Methodologie: [`canon/docs/METHODOLOGY_CO2_ASSESSMENT.md`](canon/docs/METHODOLOGY_CO2_ASSESSMENT.md)
- Single Source of Truth: [`canon/data/README_SSOT.md`](canon/data/README_SSOT.md)
- Multi-Impact-Erläuterung: [`canon/data/README_MULTI_IMPACT.md`](canon/data/README_MULTI_IMPACT.md)
- Systemgrenzen-Diagramm: [`canon/docs/figures/systemgrenzen_provolution.png`](canon/docs/figures/systemgrenzen_provolution.png)
- Schemata & Beispiele: [`canon/templates/`](canon/templates/)

---

## Peer-Review & Publikation

Das Manuskript wurde bei **Earth System Governance** (Elsevier) als Solo-Submission eingereicht und am 2026-06-22 per Desk Rejection abgelehnt (vor dem Peer Review; Ms. Ref. ESG-D-26-00069). Das damals eingereichte Dokument ist frozen — der hier im Repository sichtbare Stand entwickelt sich parallel weiter.

- Journal Submission Package: [`manuscript/JOURNAL_SUBMISSION_PACKAGE.md`](manuscript/JOURNAL_SUBMISSION_PACKAGE.md)
- Peer Review Package: [`manuscript/PEER_REVIEW_PACKAGE.md`](manuscript/PEER_REVIEW_PACKAGE.md)
- Reviewer Expectations: [`manuscript/NATURE_REVIEWER_EXPECTATIONS.md`](manuscript/NATURE_REVIEWER_EXPECTATIONS.md)
- Manuscript Draft (mit Autorennamen): [`manuscript/MANUSCRIPT_DRAFT_v0.1.md`](manuscript/MANUSCRIPT_DRAFT_v0.1.md)
- Manuscript Draft (blind): [`manuscript/MANUSCRIPT_DRAFT_v0.1_BLIND.md`](manuscript/MANUSCRIPT_DRAFT_v0.1_BLIND.md)
- Cover Letter: [`manuscript/COVER_LETTER_EarthSystemGovernance.md`](manuscript/COVER_LETTER_EarthSystemGovernance.md)
- Publication Figures: [`manuscript/figures/`](manuscript/figures/)
- Frameworks-interne Gutachten: [`manuscript/peer_reviews/`](manuscript/peer_reviews/)

---

## Praxispiloten

- **A01 (Pilot)** — Anwendungsbeispiel: [`applications/piloten/PILOT_A01_COMPLETE.md`](applications/piloten/PILOT_A01_COMPLETE.md)
- **H01 Regenerativer Hanf** — implementation-ready: [`applications/piloten/PILOT_H01_COMPLETE.md`](applications/piloten/PILOT_H01_COMPLETE.md)
- Kreislauf-Anwendungen (Auto, Gebäude, LNF): [`applications/kreislauf/`](applications/kreislauf/)

---

## Studien

- GEM-Audits (PS 3.0 vs PSU 1.1, Divergenz-Analyse zweier Prüf-Versionen; keine Reliabilitätsaussage): [`studies/GEM_AUDITS_2026-04-21/`](studies/GEM_AUDITS_2026-04-21/)

---

## Zitation

Siehe [`CITATION.cff`](CITATION.cff) oder:

> Dietz, T. (2026). *Probatio Systemica & Provolution: A Multi-Impact Framework for Climate Transformation.* https://github.com/yokadeeds-dev/Provolution

---

## Lizenz

CC0 + OHL Dual-Lizenz. Siehe [`LICENSE.md`](LICENSE.md).

Übersetzen, modifizieren, forken — ohne Rückfrage erlaubt.

---

## Autor

**Yoka** — Independent Climate Policy Researcher, Hamm, Deutschland
ORCID: [0009-0006-2349-9002](https://orcid.org/0009-0006-2349-9002)
