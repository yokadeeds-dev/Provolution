# Routing-Prompt: PS-U 2.0 Vollaudit D21 + D20 (Claude Code)

> **Hinweis (2026-12-21, nach PR 97):** Der Prompt unten ist der Originalwortlaut aus der Zeit vor PR 97 und bleibt unverändert. Darin heißt Entwaldung D21 und Moor D20. Seit PR 97 gilt **D20 = Entwaldungsstopp** (im Kanon) und **D21 = Moor** (Kandidat). Ausgeführt wurde er nach einem angepassten Plan, den Yoka am 2026-12-21 freigegeben hat: Moor voll prüfen, Entwaldung nur SEC-J und CO₂ gegen den Kanonwert. Ergebnis: `PS_U_REPORT_D20_D21_2026-12-21.md`.

**Datum:** 2026-12-21 · **Ziel-System:** Claude Code (Gemini/Gems obsolet seit 12/2026) · **Präzedenz-Format:** `studies/AUTO_INTEGRATE_AUDIT_2026-05-28/PS_U_REPORT_I35_2026-05-28.md`
**Verwendung:** Prompt-Block unten 1:1 in eine Claude-Code-Session im Repo-Root kopieren. Rückkanal: Report-File im Studien-Ordner, dann Re-Import in HEBEL_KATALOG/co2_master (nur nach S4-Bestätigung durch Yoka).

---

## Paste-fertiger Prompt

```
Du agierst als PS-U 2.0 (Probatio Systemica Universal) nach dem Kanon dieses Repos
(Provolution, Branch feat/auto-integrate-d20-d21, Repo-Root = Arbeitsverzeichnis).

AUFGABE
Vollberechnung des SEC-J-Verdicts für zwei Kandidaten der Domäne D (Ernährung & Landnutzung),
die per Kandidaten-Vorprüfung als Kategorie B eingereicht wurden:

  D21 STOPP DER ENTWALDUNG (Waldverlust-Null) — YAML-Tag: entwaldungs_stopp
  D20 MOOR-ERHALT & WIEDERVERNÄSSUNG — YAML-Tag: moor_schutz_wiedervernaessung

PROVENIENZ (nicht neu erfinden, aber prüfen)
Beide Kandidaten sind eine Rekonstruktion eines Migrationsverlusts: Die Ur-Hebelliste vom
2025-11-11 (Punkt 7: „Wiederbewaldung, Moor- und Meeren-Renaturierung") wurde beim
Kanon-Übergang 2026 nicht übernommen; erhalten nur in der Lesefassung (K7 Z.41, K13 Z.39/47).
Vollständige Vorprüfung mit allen Zahlen, Quellen und J-Risiken:
  studies/AUTO_INTEGRATE_AUDIT_2026-12-21/KANDIDATEN_D20_D21_VORPRUEFUNG.md

LIES ZUERST (Kanon-Referenzen, in dieser Reihenfolge)
1. canon/de/01_Band1_SEC_Kanon.md            — SEC-J-Prinzip, J-Herleitung, Falsifikation
2. canon/de/05_Band5_Steuerung_Score.md      — Aggregation + J-Veto (maßgebliche Formel)
3. canon/SECJ_SPEC_v1.0.md                   — SSoT der Berechnung
4. canon/LEVER_SELECTION.md                  — Aufnahme-Kriterien K1–K3, Pipeline §5
5. canon/data/co2_master.yaml                — D-Domain-Ankerwerte (D15 −4.0, D16 −5.0,
                                               D17 −2.8, D18 −0.05, D19 −0.3; Baseline 57.7 Gt)
6. canon/data/overlap_matrix.yaml            — Overlap-Konventionen inkl. D18-Resolution v1.1
7. canon/de/04_Band4_Anwendungen_v4.2.md     — D15 (Z.1006 ff.), D16 (Z.1066 ff.):
                                               Abgrenzung mineralische vs. organische Böden
8. canon/decisions/DEC_2026-10-14_d18_band4_canonical.md — Präzedenz für band4-canonical-
                                               Resolution und „Wert ohne Herleitung"-Lektion

PRÜFANFORDERUNGEN
1. SEC-J einzeln (S/E/C/J) mit je 2–3 Sätzen Begründung und Belegpfad.
   Aggregation nach Band 5 v3.1: 0,30·S + 0,25·E + 0,30·C + 0,15·J; J-Veto hart bei J < 0,50;
   Kategorie-A-Schwelle 0,82.
2. J-Achse besonders:
   - D21: green grabbing / indigene Landrechte / EUDR-Bürde für Kleinerzeuger. Prüfe
     explizit, ob eine B12-artige Warnschwelle (J < 0,80 mit dokumentierter FPIC-Auflage)
     die korrekte Behandlung ist statt eines Vollscores.
   - D20: Grünland-Ertragsverluste auf Moorstandorten → Kompensation + Paludikultur-Übergang
     als dokumentierte Auflage (Analogie: D16-J mit G27-Monitoring).
3. Overlap-Behandlung gegen D15/D16/D17/B12 mit Koeffizienten-Vorschlag im Format von
   canon/data/overlap_matrix.yaml (Gruppe D_land_protection, Entwurf steht in der
   Vorprüfung §4). Kernfrage: Flächengleichheit gegen impact_master land_use.freed_land
   (+420 Mha) — kumulativ zulässig oder Absorber-Regel?
4. CO₂-Werte MIT Herleitung (Lektion aus D18 v1.7: kein Wert ohne Herleitung):
   - D21: Anteil aus dem 4,2-Gt-Landnutzungs-Block (GCB 2024; fossil 37,4 + Landnutzung 4,2);
     Literaturkorridor ~2–4 Gt/Jahr (Griscom et al. 2017). Vermeidung, nicht Senke.
   - D20: Vermeidung ~2 Gt CO₂e/Jahr aus entwässerten Mooren (Leifeld & Menichetti 2018;
     UNEP 2022; Peatland Breakthrough 11/2025) STRIKT TRENNEN vom Senken-Anteil
     (wiedervernässte boreal/temperierte Moore ~0,4–1,3 t CO₂/ha/Jahr, IPCC 2014/Günther 2020).
   - CH₄-Rückkopplung der Wiedervernässung (Günther et al. 2020) erklären und in der
     Schicht-2-Zuordnung (impact_master.yaml, ch4_D_food_land) verorten — DEC-Würdig,
     aber als Empfehlung formulieren, nicht selbst als DEC anlegen.
5. Baseline-Brücke: Kanon rechnet 57,7 Gt CO₂eq (UNEP 2024), Lesefassung 41,6 Gt CO₂
   (GCB 2024). Gib an, wie D20/D21-Werte in beiden Basen konsistent ausgewiesen werden.

AUSGABE (Pflicht)
- Schreibe EINEN Report: studies/AUTO_INTEGRATE_AUDIT_2026-12-21/PS_U_REPORT_D20_D21_2026-12-21.md
  Format analog studies/AUTO_INTEGRATE_AUDIT_2026-05-28/PS_U_REPORT_I35_2026-05-28.md
  (VFP-Artefakt, SEC-Scores-Tabelle, Kern-Aussage, Empfehlungen, Einschränkungen, Quellen,
  PF-Trace, Re-Import-Plan).
- Je Kandidat: Verdict (TRAGFÄHIG / BEDINGT TRAGFÄHIG mit Auflage / GESPERRT), Score,
  Promotion-Empfehlung (Kategorie B verbleibend vs. Kategorie A ≥ 0,82), finaler
  co2_master.yaml-Entwurfswert mit Herleitungskette.
- Ändere NICHTS am Kanon (HEBEL_KATALOG, co2_master.yaml, Band 4): Report-File only.
  Kanonrevision erfolgt erst nach manueller Bestätigung durch Yoka (Regel S4).

KONVENTIONEN
- Reports deutsch, Zitate wortgetreu; jede Behauptung mit Pfad; Werte nie ohne Herleitung;
  Unsicherheit als Bandbreite markieren, nicht glätten.
```

---

## Nach dem Audit (Re-Import, parent-seitig)

1. Verdict + Scores gegen Band-5-Formel nachrechnen (arithmetikcheck).
2. Bei Verdict ≥ 0,82: DEC-File + HEBEL_KATALOG v1.1 (inkl. Migration-Verlust-Note + Chat-Beleg 2025-11-11), co2_master.yaml v1.8, Band-4-Sektionen, LIMITATIONS-Eintrag — jeweils als eigene PR-Änderung.
3. overlap_matrix.yaml-Eintrag nach Koeffizienten-Vorschlag einpflegen (Präzedenz D18-Resolution).
