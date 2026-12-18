# DEC 2026-12-18: Just Transition als Querschnitts-Auflage

**Status:** ✅ ENTSCHIEDEN 2026-12-18 (Yoka: „Die Kanonänderung hat Mein Ja“) · **Datum:** 2026-12-18
**Betroffen:** `canon/data/impact_master.yaml` v2.12 · `canon/de/04_Band4_Anwendungen_v4.2.md` und `canon/en/04_Band4_Applications_EN.md` (E21) · `canon/de/HEBEL_KATALOG_v1.0.md` v1.14 · `canon/STATUS.md`

## Anlass

Frage von Yoka: Ist im Kanon konkret geregelt, dass Menschen, die durch die Transformation ihre Arbeit verlieren, integriert werden? Nach Yokas Erinnerung galt das weit über Stahl hinaus, auch für Beton- und Waffenindustrie.

## Befund

| Stelle | Stand vor dieser Entscheidung |
|---|---|
| `implementation_constraints.B11` | Standortgarantie, Umschulung, Tarif; laut B11-Korrektur vom 2026-05-29 nur noch für den H₂-Pfad relevant |
| `implementation_constraints.B09` | Arbeitnehmervertretung, nur beim Design der Tracking-Systeme |
| Band 4 E21 | Just Transition allgemein (Fonds, Pilotregionen), keine Pflichtbausteine, Fallbeispiele ohne Quelle |
| Band 4 C11 | Verweis auf E21, keine eigene Auflage |
| `PS_3.0_ROUTING_D17a_B13.md` | Hafen-Arbeitsplätze als offene Frage |
| Übrige Sektoren (Bau, Automobil, Chemie, Rüstung) | nicht geregelt |

Ursache der Lücke: Auflagen entstanden vor allem bei J < 0,80. Ein Hebel mit hohem J kann trotzdem in einem Sektor Stellen abbauen.

Die breitere Formulierung steht im MMM-Original (KI-Dialog, außerhalb dieses Repos): Umschulungsfonds für Brachflächenregionen und ehemals von der Rüstung Abhängige, dazu Aussagen zu weiteren Industrien. Sie ist Herkunft der Idee, kein Beleg. Ihre Zahlen (Dauer der Umschulung, Anteil gehaltenen Personals, „keine Jobverluste“) sind ohne Quelle und werden nicht übernommen.

## Entscheidung

Eine hebelübergreifende Auflage für alle Hebel, deren Umsetzung in einem Sektor Arbeitsplätze abbaut, **unabhängig vom J-Wert**. Vier Pflichtbausteine:

1. Umschulung mit Einkommenssicherung während des gesamten Übergangs
2. Ersatzarbeitsplätze oder Standortbindung in derselben Region
3. Mitsprache der Belegschaften und der übrigen Betroffenen bei der Übergangsplanung
4. Reintegration in Arbeit als Ziel, mit Monitoring über die Wiederbeschäftigungsquote

Sektoren: Stahl, Zement/Beton/Bau, Automobil, Chemie, fossile Energie, Häfen/Schifffahrt, Rüstung (Beschäftigte bei Konversion). Die Zuordnung zu Hebeln (B11, J01, I33, B08, C11, B13) nennt Beispiele und ist nicht abschließend.

## E21-Fallbeispiele

| Vorher | Jetzt |
|---|---|
| Deutschland: „€40 Mrd Just-Transition-Fund (2019), Jobs protected“ | Bis zu €40 Mrd bis 2038 und Anpassungsgeld nach § 57 KVBG, beide belegt; „Jobs protected“ gestrichen |
| Schottland: „Offshore-Wind, 80% Erfolg“ | Kein Beleg für 80 %. Ersetzt durch WRI 2021: 68 % bzw. 89 % in Arbeit, rund die Hälfte davon weiter in Öl und Gas, Rücklauf 36 % |
| USA: „Regionen verarmt, Backlash (Trump)“ | Ersetzt durch Krause 2023 (Belfer Center); die politische Zuschreibung ist gestrichen |

## Bewusst nicht geändert

- Keine S-, E-, C-, J- oder SEC-J-Werte, keine Schwellen, keine CO₂-Werte, keine Hebel-Anzahl
- B09- und B11-Auflage bleiben wörtlich bestehen
- Kein eigener Hebel für Rüstungs-Konversion; das wäre eine eigene Entscheidung
- Manuskript v0.1 (eingefroren)

## Offen

- Zielwert für die Wiederbeschäftigungsquote
- Eigener Hebel für Rüstungs-Konversion: ja oder nein
- Übrige Zahlen in E21 ohne Einzelquelle (unter anderem €100 Mrd Fonds, 10x ROI, Gerechtigkeits-Index) und die Job-Bilanz +40/−15 Mio, die nur pauschal auf IPCC/IEA verweist

## Prüfung

`_tools/spec_consistency_audit.py --ci` und `_tools/build_impact_references.py --validate` nach der Änderung.
