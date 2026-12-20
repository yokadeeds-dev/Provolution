# Protokoll: Unabhängiger SEC-J-Test (Roadmap Paket 2)

**Version:** 2.0 (Entwurf zur Vorab-Registrierung) · **Datum:** 2026-12-20 (v1.0: 2026-10-14) · **Status:** ⏳ geplant, noch keine Datenerhebung
**Entscheidung:** [`canon/decisions/DEC_2026-10-14_secj_independent_test.md`](../../canon/decisions/DEC_2026-10-14_secj_independent_test.md) · geändert durch [`DEC_2026-12-20_unabhaengiger_test_optionen`](../../canon/decisions/DEC_2026-12-20_unabhaengiger_test_optionen.md)
**Dateien:** `build_case_packets.py` (Fallauswahl + Fallmappen) · `case_packets/` · `vergleichsfaelle/` (schwache Vergleichsfälle + Quellen) · `cases.csv` (Rollen, nicht an die Bewerter:innen geben) · `RUBRIC.md` · `score_sheet_template.csv` · `analyze.py` · `regel_probe.py` (Probe der Entscheidungsregel) · `author_scores.csv` (versiegelt bis zur Auswertung; Hinweis 2026-12-12: die Werte stammen aus `canon/data/impact_master.yaml` und sind im öffentlichen Repo einsehbar, die Verblindung gilt daher nur für die Rater-Unterlagen, nicht für die Autoren-Werte) · `RECRUITMENT_TEMPLATE.md`

> **Geändert mit v2.0 (vor jeder Datenerhebung):** Maßstab sind nur noch die externen Bewertungen. Vier schwache Vergleichsfälle sind Pflicht, `?` ist erlaubt, und pauschale Einheitswerte fallen durch. `author_scores.csv` enthält weiter die Autoren-Werte vom Stand impact v2.14; sie werden nur mitberichtet.

> **Note for external readers (EN):** Pre-registration draft for an independent inter-rater test of the SEC-J scores. External raters score 16 blinded descriptions (12 levers and 4 weak comparison cases) with an anchored rubric. A pre-specified script decides on agreement among the raters (Krippendorff's α) and on whether they separate weak from strong cases. The authors' earlier scores are reported for comparison only. No data have been collected yet.

---

## 1. Fragen und Hypothesen

| # | Frage | Maßstab | Kennzahl |
|---|---|---|---|
| **F1 (Hauptfrage)** | Bewerten unabhängige Fachleute mit derselben Skala übereinstimmend? | entscheidet | Krippendorff-α (Intervall), mittlere SD je Fall |
| **F2 (Hauptfrage)** | Trennen sie die vier schwachen Vergleichsfälle von den Band-4-Hebeln? | entscheidet | Abstand der Mittelwerte, exakter Permutationstest |
| F3 | Wie weit liegen sie von den früheren Autoren-Werten entfernt, stimmt die Rangfolge? | nur berichtet | MAE, Anteil \|Δ\| ≤ 0,10, Spearman-ρ |
| F4 | Erkennen sie dieselben Gerechtigkeits-Warnungen? | nur berichtet | Cohen-κ (J < 0,80); Zahl der J-Vetos (J < 0,50) |

Dass die vier Vergleichsfälle schwächer sind, ist die **Annahme des Tests**: Der Kanon führt sie in `canon/LEVER_SELECTION.md` §4 als verworfen oder zurückgestellt. Bewerten die Externen sie gleich gut oder besser, ist das ein Befund über die Auswahl des Kanons und wird so berichtet.

## 2. Design

- **Arm A (Kern, startbereit):** 12 Klima-Hebel aus dem Kanon, verblindet, mit einer Bewertungsskala mit festen Ankerpunkten (`RUBRIC.md`).
- **Arm B (Pflicht seit v2.0):** 4 verworfene oder zurückgestellte Optionen aus `canon/LEVER_SELECTION.md` §4 als schwache Vergleichsfälle: Biokraftstoffe, Kernkraft-Neubau, BECCS/DAC, Solar-Geoengineering. Neutrale Fallmappen mit Quellen in `vergleichsfaelle/`. Die Autoren vergeben dafür keine Werte.
- Kein Test der Vorhersagekraft (dazu: `studies/ILLUSTRATIVE_CASES_2026-05-30/` §7). Hier geht es um Reliabilität und Reproduzierbarkeit.

## 3. Fälle

Deterministische Auswahl (`build_case_packets.py`, seed 42) aus den 20 individuell bewerteten Hebeln mit Vollabschnitt in Band 4 v4.2:

- **12 Band-4-Fälle**, geschichtet nach Domäne (B 3 · C 2 · D 3 · K 2 · I 1 · J 1). Der Hebel mit dem niedrigsten J (B09, J = 0,72) ist Pflicht.
- **2 Trainingsfälle** (T01, T02) nur zur Kalibrierung, nicht ausgewertet.
- **4 Vergleichsfälle** (Arm B).
- Fall-Codes F01–F16 ohne Hebel-ID, alle 16 gemeinsam zufällig gemischt. Welche Fälle Vergleichsfälle sind, steht nur in `cases.csv` und wird den Bewerter:innen nicht gesagt.
- **Fallmappen** = Band-4-Abschnitt ohne alle Autoren-Bewertungen (Scores, SEC-Nachweis, Agentic-Abschnitt, Kanon- und Archiv-Verweise, Hebel-Kürzel). Eine automatische Leak-Prüfung bricht ab, falls Score-Spuren übrig bleiben (zusätzlich Check 13 in der CI).

## 4. Bewerterinnen und Bewerter

- **Anzahl:** mindestens 3, Ziel 5.
- **Unabhängigkeit:** keine Mitautorschaft, keine Beteiligung an Provolution, keine Kenntnis der Autoren-Scores.
- **Fachliche Mischung:** Klimapolitik oder Governance · Energiesysteme, Ökobilanz oder Technik · Sozialwissenschaft oder Klimagerechtigkeit.
- **KI-Systeme** sind keine Bewerter im Sinne dieses Tests. Ein KI-Durchlauf darf als getrennt berichteter Vergleich laufen, zählt aber nicht als externe Prüfung (STATUS §4).

## 5. Ablauf

1. **Vorab-Registrierung** (z. B. OSF): Dieses Protokoll, `RUBRIC.md`, die Fallmappen und `analyze.py` werden mit Commit-Hash eingefroren, **bevor** Bewertungen eingehen.
2. **Versand:** Die Bewerter erhalten **nur** das Paket aus `case_packets/`, `RUBRIC.md` und `score_sheet_template.csv`, **keinen Link zum Repo**. Das Repo ist öffentlich und enthält die Autoren-Scores und die Rollen der Fälle.
3. **Einführung** (30 min): Skala erklären, Trainingsfälle T01 und T02 bewerten, nur über die Skala sprechen, nie über Werte der Autoren.
4. **Bewertung:** 16 Fälle, unabhängig, ohne Austausch untereinander, etwa 3–4 Stunden. `?` ist erlaubt, wenn Fallmappe und Fachwissen für eine Achse nicht reichen.
5. **Wiederholung:** 6 zufällig gewählte Fälle nach mindestens 14 Tagen erneut (Test-Retest, `runde = 2`).
6. **Auswertung:** `python analyze.py`, erst nachdem alle Bewertungen vorliegen.

**Bekannte Einschränkungen:**

- Die früheren Autoren-Werte der 12 Band-4-Fälle liegen eng beieinander (SEC-J 0,85–0,93). Sehen die Externen das ebenso, ist nur „grob bestanden“ erreichbar.
- Die Fallmappen aus Band 4 enthalten Angaben des Frameworks, die nicht alle belegt sind; die Vergleichsfälle sind mit Quellen neu geschrieben und nennen Nachteile offener. Ein Teil des Abstands kann daran liegen, nicht an der Maßnahme.
- Die Vergleichsfälle sind an Stil und Bekanntheit teilweise erkennbar. Der Fall BECCS/DAC fasst zwei Techniken zusammen.
- Vertauschen alle Bewerter:innen zwei Band-4-Hebel gleich, bemerkt das die Übereinstimmung nicht. Dafür wird die Rangfolge gegenüber den früheren Autoren-Werten mitberichtet.

## 6. Auswertung (vorab festgelegt)

`analyze.py` berechnet je Achse und für SEC-J: Krippendorff-α über alle 16 Fälle und getrennt über die 12 Band-4-Fälle, die mittlere Streuung zwischen den Bewerter:innen und den Abstand der beiden Gruppen mit exaktem einseitigem Permutationstest. Nur berichtet werden ICC(2,1) und ICC(2,k), der Anteil `?`, MAE und Spearman-ρ gegenüber den früheren Autoren-Werten, κ für die J-Warnschwelle und die Zahl der J-Vetos. Selbsttest: `python analyze.py --selftest`.

## 7. Entscheidungsregeln (vorab festgelegt, umgesetzt in `analyze.py → verdict()`)

**Bestanden** nur, wenn alles zutrifft:

1. α(SEC-J) über alle 16 Fälle ≥ 0,667 (ab 0,80 „zuverlässig“, darunter „vorläufig“). Geben alle überall denselben Wert, ist α nicht berechenbar; das zählt als nicht bestanden.
2. Mittlere Streuung zwischen den Bewerter:innen auf jeder Achse ≤ 0,20.
3. Trennschärfe: Die Band-4-Fälle liegen im Mittel mindestens 0,10 über den Vergleichsfällen, p ≤ 0,05.
4. Höchstens 25 % der Gesamtwerte fehlen wegen `?`.
5. α(SEC-J) nur über die 12 Band-4-Fälle ≥ 0,667.

**Grob bestanden:** 1 bis 4 erfüllt, 5 nicht. Die Skala trennt dann stark von schwach, aber die Hebel untereinander nicht verlässlich. **Sonst nicht bestanden.** Die Autoren-Werte gehen in das Ergebnis nicht ein.

**Probe der Regel** mit je 5 erfundenen Bewerter:innen (`python regel_probe.py`, 100 Durchläufe je Zeile, bei festen Werten einer):

| Art | Verhalten der Bewerter:innen | bestanden | grob | nicht |
|---|---|---:|---:|---:|
| wertlos | alle geben überall 0,50 | 0 % | 0 % | 100 % |
| wertlos | alle geben überall 0,75 | 0 % | 0 % | 100 % |
| wertlos | alle geben überall 0,90 | 0 % | 0 % | 100 % |
| wertlos | alle geben überall 1,00 | 0 % | 0 % | 100 % |
| wertlos | überall 0,90 mit kleinem Rauschen (0,05) | 0 % | 0 % | 100 % |
| wertlos | jede Person ihr eigener Pauschalwert | 0 % | 0 % | 100 % |
| wertlos | reiner Zufall zwischen 0,80 und 1,00 | 0 % | 0 % | 100 % |
| wertlos | reiner Zufall zwischen 0 und 1 | 0 % | 0 % | 100 % |
| wertlos | einig, aber Fälle zufällig vertauscht | 4 % | 1 % | 95 % |
| brauchbar | Band-4-Hebel breit gestreut, Rauschen 0,05 | 100 % | 0 % | 0 % |
| brauchbar | Band-4-Hebel breit gestreut, Rauschen 0,10 | 79 % | 21 % | 0 % |
| brauchbar | frühere Autoren-Werte, Rauschen 0,05 | 1 % | 99 % | 0 % |
| brauchbar | frühere Autoren-Werte, Rauschen 0,10 | 0 % | 100 % | 0 % |
| brauchbar | nur zwei Schubladen: Band 4 0,90, Rest 0,30 | 0 % | 100 % | 0 % |

Pauschalwerte und reiner Zufall fallen durch. Unter der Regel von v1.0 galten überall 0,90 oder 1,00 noch als „reproduziert“.

| Ergebnis | Folge im Repo |
|---|---|
| bestanden | Die **Skala** gilt als unabhängig anwendbar. Die Mittelwerte der Externen werden neben die Autoren-Werte gestellt, Abweichungen einzeln begründet. STATUS §4 und LIMITATIONS werden aktualisiert |
| grob bestanden | Nur die Trennung stark/schwach gilt als bestätigt. Ranglisten oder Vergleiche zwischen den Hebeln sind nicht gestützt |
| nicht bestanden | Die Scores werden als „Autoren-Urteil, nicht unabhängig bestätigt“ gekennzeichnet, die Skala wird überarbeitet. LIMITATIONS bekommt einen neuen Punkt |

Auch ein bestandener Test bestätigt nicht die Autoren-Werte selbst, sondern nur die Skala.

Die Ergebnisse werden **unabhängig vom Ausgang** im Repo veröffentlicht.

## 8. Daten und Datenschutz

- Bewerter erscheinen nur unter Pseudonym (R01 …). Die Zuordnung zu Personen liegt außerhalb des Repos.
- Es werden keine personenbezogenen Daten erhoben außer Fachgebiet und Jahren an Erfahrung (Angabe freiwillig).
- Einwilligung per Rekrutierungs-Mail (`RECRUITMENT_TEMPLATE.md`).

## 9. Offen (Entscheidungen des Autors, siehe Decision-Datei)

Wer rekrutiert, ob es eine Aufwandsentschädigung gibt und die Plattform für die Vorab-Registrierung.
