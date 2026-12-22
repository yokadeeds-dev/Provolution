# Belege: Kanon-Zahl gegen Quelle (Stufe 1)

Prüfer: `_tools/check_belege.py` · Daten: `canon/data/belege.yaml` · CI: `data-consistency`

## Schema

| Feld | Inhalt |
|---|---|
| `ziel` | Pfad der Kanon-Zahl, z. B. `co2_master.yaml#domains.B_production.apps.B07_kreislaufwirtschaft` |
| `wert` | Kanon-Wert, muss mit dem YAML übereinstimmen |
| `rolle` | `einsparung` oder `bestand`: was der Kanon-Wert bedeutet |
| `zahlen.<name>` | `wert`, `einheit`, `bedeutung` (`einsparung`, `anteil`, `minderungsanteil`, `bestand`, `rate`, `flaeche`; `anteil` = Anteil an etwas, trägt nie einen Kanon-Wert; `minderungsanteil` = wegfallender Anteil eines Bestands in %, höchstens 100, nur zusammen mit einem `bestand`), `quelle`, `zitat` |
| `zahlen.<name>.art` | leer = Messgröße aus der Quelle · `annahme` = Setzung von Provolution (z. B. Zielfläche), optional mit `obergrenze` {quelle, wert, zitat} · `ohne_quelle` = Messgröße ohne Primärquelle |
| `rechnung` | Ausdruck aus den Namen unter `zahlen`; erlaubt: `+ - * /`, `mitte(a, b)`, `C_ZU_CO2` (44/12) |

Quelltypen unter `quellen`:

- `intern`: Text im Repo (z. B. Band 4). Zeigt nur, dass Kanon und Band 4 übereinstimmen. **Keine Primärquelle.**
- `auszug`: kurzer Textauszug unter `canon/belege/auszuege/`. Mit `pdf_sha256` ist er gegen das PDF geprüft, ohne nicht.
- `ausstehend`: Quelle bekannt, Zitat noch nicht abgelegt. Zahl und Rechnung werden geprüft, das Zitat nicht.

Das Repo ist öffentlich. Deshalb nur kurze Zitate, keine ganzen PDFs.

## Was rot wird

Die Fehlercodes stehen oben in `_tools/check_belege.py`. Kurz: Zahl ohne Beleg, Annahme über der Obergrenze aus der Quelle, Drift, Zitat nicht in der Quelle, Zahl nicht im Zitat, Rechnung geht nicht auf, Bedeutung passt nicht (ein Anteil trägt keine Einsparung).

## Sagt der Prüfer Nein?

`canon/belege/fehlfaelle/` enthält absichtlich falsche Belege, darunter den alten B07-Fall (45 % Anteil als Einsparung). `--selbsttest` läuft in jeder CI. Winkt der Prüfer einen davon durch, wird die CI rot.

## Prognosen für nicht belegte Hebel

`canon/data/zu_pruefen.yaml` hält Hebel mit dem Status „zu prüfen“. Jeder Eintrag hat eine Potenzialrechnung mit Spanne. Jede Eingangszahl nennt eine `quelle` oder trägt `art: annahme`. Die Prognosen zählen **nie** in die Kanon-Summe. Der Prüfer rechnet Spannen und Summe nach und wird rot, wenn eine Prognose zugleich als Kanon-Wert steht.

## PDF-Abgleich (lokal)

```
pip install pypdf
python _tools/check_belege.py --pdf emf2019=PFAD/zum/bericht.pdf
```

Stehen alle Zitate im PDF, den ausgegebenen Hash als `pdf_sha256` der Quelle eintragen.

## Grenze

`bedeutung` setzt ein Mensch. Der Prüfer kontrolliert nur, ob sie zur Rolle des Kanon-Werts passt. Ob die Quelle inhaltlich das Richtige meint, prüft er nicht (Stufe 2 und 3).
