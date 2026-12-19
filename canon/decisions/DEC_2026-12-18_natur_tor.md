# DEC 2026-12-18: Natur-Veto als eigenes Tor (J-Nature)

**Status:** ✅ ENTSCHIEDEN 2026-12-18 (Yoka: „A1“); der Wortlaut dieser Umsetzung gilt mit dem Merge durch Yoka · **Datum:** 2026-12-18
**Betroffen:** `canon/de/06_framework_extensions_v2.0_SECJ.md` (neu §12) · `canon/de/01_Band1_SEC_Kanon.md` und `canon/en/01_Band1_SEC_Canon_EN.md` (§2.4) · `canon/de/05_Band5_Steuerung_Score.md` und `canon/en/05_Governance_Score_EN.md` · `canon/STATUS.md` · `canon/LIMITATIONS.md`
**Herkunft:** [Probatio-Familia, `j-nature/`](https://github.com/yokadeeds-dev/Probatio-Familia/tree/main/j-nature): `DEC_2026-06-04_J-Nature.md`, `J_NATURE.md`

## Anlass

Yoka will, dass das Natur-Veto Teil der Provolution ist. Bisher lag es nur in Probatio-Familia und im Vollwerk.

## Befund: warum es fehlte

- J-Nature-Entscheidung vom 2026-06-04, §12: J ist Kern der „eingefrorenen Framework-Identität“, die Aufnahme „eine separate spätere G4“, also eine Grundsatzentscheidung von Yoka.
- §12 nennt keinen Grund. Nach der Entscheidung zur Trennung vom 2026-06-02 sollte die laufende Einreichung bei *Earth System Governance* nicht verwässert werden. Dass §12 darauf beruht, ist ein Schluss, kein Zitat.
- Das Journal hat abgelehnt (Desk Rejection), das Manuskript ist nirgends eingereicht (`canon/STATUS.md` §4). Der Grund ist entfallen.

## Entscheidung

1. Das Einfrieren des SEC-J-Kerns gegenüber J-Nature ist aufgehoben. Das eingereichte Manuskript v0.1 bleibt eingefroren.
2. Das Natur-Veto wird ein **eigenes Tor** neben dem J-Veto, kein Bestandteil des J-Werts.
3. Es gilt die **volle Veto-Kaskade** mit fünf Stufen.
4. **Stufe 4 bleibt streng:** Eine Ausnahme gibt es nur bei globaler Redundanz **und** nacktem Überleben der Menschheit. Die lockerere Fassung („wichtiger Zweck für die Menschheit“) ist verworfen.

Die Regel steht in `canon/de/06_framework_extensions_v2.0_SECJ.md` §12.

## Abweichungen von der Herkunftsfassung

| Punkt | J-Nature (2026-06-04) | Provolution | Grund |
|---|---|---|---|
| Verrechnung | `J_wirksam = min(J_Mensch, 1 − J_Natur)` | getrenntes Tor, J bleibt unverändert | Die Veto-Bedingung ist dieselbe (J_Mensch < 0,50 oder J_Natur > 0,50). Mit `min` würde aber schon J_Natur = 0,15 ein J von 0,90 auf 0,85 senken und die SEC-J-Werte verschieben. |
| Auslöser | Kaskade „für Projekte/Eingriffe“, in der Formel nicht genannt | ausdrückliche Eingangsfrage | V, K und U messen die Schutzwürdigkeit, nicht den Schaden. Ohne Eingangsfrage könnte der Schutz einer bedrohten Mangrove selbst ein Veto auslösen. |

## Bewusst nicht geändert

- Keine S-, E-, C-, J- oder SEC-J-Werte, keine CO₂-Werte, keine Hebel-Anzahl, keine YAML-Dateien
- J-Veto (J < 0,50), Gewichte und Verdict-Schwellen
- Manuskript v0.1 (eingefroren) und der Entwurf v0.2. Dort kommt das Natur-Tor höchstens als Ausblick vor; das ist eine eigene Änderung.
- Protokoll und Skala des unabhängigen SEC-J-Tests: Sie prüfen J für Menschen, das Tor ist davon getrennt.
- Nicht übernommen: Naturanwalt, Vier-Gate-Modell der Tiernutzung, Schutzzonen. Sie bleiben in Probatio-Familia und im Vollwerk.

## Offen

- **Prüfung der 49 Hebel:** steht aus. Bis dahin ist für keinen Hebel ausgesagt, dass er das Natur-Tor besteht. Vorrang haben Hebel mit möglichem Eingriff: C11, C12, B12, D19, K03. Ein Veto ist dort möglich, das Ergebnis ist offen.
- **Kalibrierung:** Die Schwelle 0,50 und die Skalen sind normative Setzungen, keine Messwerte.
- Probatio-Familia rechnet weiter mit der `min`-Fassung. Die Veto-Bedingung ist gleich, der ausgewiesene J-Wert nicht. Eine Angleichung ist eine eigene Entscheidung.

## Prüfung

`_tools/spec_consistency_audit.py --ci` und `_tools/build_impact_references.py --validate` nach der Änderung.
