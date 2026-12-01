# DEC 2026-12-01: Klarstellungen zu vier offenen Canon-Fragen (aus der PF-Runtime)

**Status:** ✅ Entscheidung von Yoka (2026-12-01, „Nach Empfehlung“), von Claude nach Prinzip (a)–(c) vorbereitet · **Datum:** 2026-12-01
**Anlass:** Testläufe 5–12 der Probatio-Familia-Runtime (`yokadeeds-dev/Probatio-Familia`, `docs/DEC_2026-11-28_PF_Quellen-Bindung_Befehls-Stopp_E0.md`, Punkt 43). Die PF-Runtime wandte diese Auslegungen schon an. Hier werden sie im Canon nachgezogen, damit beide nicht auseinanderlaufen.
**Grundsatz:** Keine Gewichte, Schwellen oder Verdikt-Bänder ändern sich. Es sind Klarstellungen offener Stellen.

| # | Frage | Entscheidung | Stelle |
|---|---|---|---|
| 1 | Wertebänder für Einzelwerte S/E/C/J | Keine eigenen Bänder. Einzelwerte brauchen Beleg, Rundung auf 0,05 und `?` bei fehlender Information. Gewichte, Schwellen und Verdikt-Bänder für den Gesamtscore bleiben die des Canon. | nur diese Datei |
| 2 | „S < EG-3“ (PV, UNSUBSTANTIATED) | S < 0,35, die Untergrenze des EG-3-Bands | `07_Probatio_Veritatis_v2.0_2.md` |
| 3 | Veto aus `?` bei PS-U:JUSTICE | Kein Veto aus `?`. Das J-Veto folgt nur dem belegten J. | `06_framework_extensions_v2.0_SECJ.md` |
| 4 | PP: Verknüpfung von C_ext und C_int | C = (C_ext + C_int) / 2, mit Einzelwerten und Grenzfall-Hinweis | `14_Probatio_Philosophica_v1.0.md` |

## Prüfung
`_tools/spec_consistency_audit.py` nach der Änderung. Die Datei und die drei Klarstellungs-Blöcke ändern keine Formel.
