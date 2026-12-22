# DEC 2026-12-22: Boden-und-Arten-Profil eingeführt, MSA-Werte zurückgezogen

**Status:** vorgeschlagen im Pull Request, gilt mit dem Merge · **Datum:** 2026-12-22
**Auftrag:** Yoka, 2026-12-22, 08:17 Uhr (Entscheidungskarte „Soll das Boden-und-Arten-Profil in den Kanon?“, gewählt: „Profil ja, alte Werte zurückziehen“)
**Grundlage:** `studies/BODENSANIERUNG_2026-12-22/ENTWURF_BODEN_ARTEN_PROFIL_2026-12-22.md`
**Betroffen:** SEC-J-Spec §13 (neu) · `boden_arten_profil.yaml` (neu) · `impact_master.yaml` v2.25 · `check_belege.py` · STATUS · LIMITATIONS · Snapshots mit MSA-Werten

## Entscheidung

1. **Profil als Regel:** vier Felder (Schadstoff, Giftwirkung, Bodenleben, Arten über dem Boden), fünf Zeichen (+, 0, −, ±, ?). Jedes Zeichen außer „?“ braucht einen Beleg.
2. **Kein Verrechnen** mit CO₂, SEC-J oder zu einer Gesamtnote. Das Natur-Tor bleibt vorrangig.
3. **Pflicht** für B12 und D14 bis D22, freiwillig für alle anderen Hebel.
4. **Zurückgezogen:** MSA 0,58 → 0,72 (+24 %), H01 0,42 → 0,54 und die davon abhängige Spalte „Bio“ im Band-5-Baustein. Keine dieser Zahlen hat eine Quelle.

## Begründung

- Das Fachmodell GLOBIO 4 schätzt den weltweiten MSA-Wert für 2015 auf 0,56 und sieht bis 2050 in allen drei Szenarien einen Rückgang ([Schipper 2020](https://doi.org/10.1111/gcb.14848)). Ein Anstieg um 0,14 bräuchte eine eigene Rechnung.
- MSA erfasst Metalle und Pestizide nicht und ist für Bodensanierung blind.

## Absicherung

`check_belege.py` macht die CI rot, wenn ein Zeichen ohne Beleg steht, ein Minus keine Auflage hat, ein Pflicht-Hebel fehlt oder ein MSA-Wert ohne Quelle zurückkehrt.

## Unverändert

CO₂-Summe (−32,54 Gt), 56 Hebel, Prognosezeile, S, E, C, J, SEC-J und Natur-Tor.

## Offen

- Von zehn Pflicht-Hebeln ist nur D14 teilweise geprüft, die übrigen neun stehen auf „?“.
- Pestizide, Lebensräume und Wasser im selben Block von `impact_master.yaml` stehen ebenfalls ohne Quelle dort. Sie sind nicht Teil dieser Entscheidung.
- Auswahl der Felder und Zeichen ist eine Setzung, keine Messung.
