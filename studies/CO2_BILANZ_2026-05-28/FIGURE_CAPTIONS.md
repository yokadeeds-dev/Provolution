# Provolution CO₂-Bilanz — Abbildungslegenden (submission-ready)

Monte-Carlo-Unsicherheitsstudie, n = 10 000 Iterationen pro Szenario, seed = 42.
Datengrundlage: `co2_master.yaml` v1.11 (Schicht 1 = −40,32 Gt, live gelesen) + Bilanz-Studie §6. Stand 2026-12-20 (indirekte Domänen A, E bis H nicht addiert, D17 Hanf vorläufig −0,12).
Globale Baseline: UNEP Emissions Gap Report 2025 (Jahr 2024) = 57,7 Gt CO₂eq/yr; live aus `canon/data/co2_master.yaml`.

Szenarien:

| Kürzel | Szenario | impl | rebound | Median (Gt CO₂eq/yr) | 90 % KI | % Baseline |
|---|---|---|---|---|---|---|
| **S** | Stresstest 50 %-Umsetzung | 50 % | 30 % | −8,5 | [−12,6; −4,8] | 14,7 % |
| **A** | konservativ-realistisch | 70 % | 20 % | −21,1 | [−26,7; −16,1] | 36,6 % |
| **B** | mittel-realistisch (Erwartungswert) | 75 % | 15 % | −31,6 | [−38,8; −25,1] | 54,7 % |
| **C** | optimistisch-realistisch | 85 % | 8 % | −46,8 | [−56,4; −38,1] | 81,2 % |

Negative Werte = Netto-Reduktion. Alle Kennzahlen sind reproduzierbar aus
`monte_carlo.py` (Single Source of Truth); die Figuren-Skripte importieren das
Modul und hartkodieren keine Zahlen.

---

## Figure 1 — Szenario-Verteilungen
**Datei:** `Figure_MonteCarlo_CO2.png` / `.svg` · Skript: `figure_monte_carlo.py`

Violin-Darstellung der vollständigen Netto-CO₂-Bilanz-Verteilung (n = 10 000) für
die vier Szenarien S/A/B/C. Pro Szenario überlagert: Median (weißer Punkt),
50 %-Interquartilbereich (dicker Balken, p25–p75) und 90 %-Konfidenzintervall
(dünner Whisker, p5–p95). Die rote gestrichelte Linie markiert Net-Zero
(−57,7 Gt CO₂eq/yr = vollständige Kompensation der globalen Baseline). Median-
Beschriftungen geben den prozentualen Anteil an der Baseline an. Kein Szenario
erreicht im Median die Net-Zero-Schwelle. Szenario C (optimistisch-realistisch)
liegt mit 81 % auf dem Klima-positiv-Pfad (ab 60 %), Szenario B mit 55 % knapp darunter.

## Figure 2 — Sensitivitätsanalyse
**Datei:** `Figure2_Sensitivity.png` / `.svg` · Daten: `variance_contributions.csv`

Fraktionaler Beitrag jeder Eingangsgröße zur Gesamtvarianz der Netto-Bilanz,
getrennt nach Szenario. Berechnet als First-Order-Kovarianz-Zerlegung
Var(netto) = Σᵢ Cov(Xᵢ, netto), gültig, weil die Netto-Bilanz die exakte Summe
ihrer Komponenten ist; die Anteile summieren sich pro Szenario auf 100 %
(`sum_check`-Spalte). Schicht 1 (direkte Hebelwirkung, gekoppelt an die
Umsetzungsrate) dominiert die Unsicherheit in allen Szenarien (52–108 %). Der
**negative** Rebound-Beitrag (−27 % bis 0 %) ist kein Artefakt: Rebound ist
antikorreliert zur Netto-Reduktion und **dämpft** daher die Varianz; sein Betrag
sinkt von Szenario S (hohe Rebound-Rate) zu C (niedrige Rate). Material-Engpässe
und klimatische Verschlechterung tragen durchweg < 5 % bei — die additive
Eingangsunsicherheit dieser Verlustterme ist gegenüber der multiplikativen
Umsetzungsunsicherheit vernachlässigbar.

## Figure 3 — Schicht-Herleitung (Waterfall)
**Datei:** `Figure3_Waterfall.png` / `.svg`

Additive Herleitung der Netto-CO₂-Bilanz aus den Modellschichten, Mittelwerte je
Schicht. Reduktionen (Schicht 1 direkt, Schicht 2 Kaskaden, Schicht 3
Folgewirkungen) wirken nach unten; Verlustterme (Rebound, Material-Engpässe,
klimatische Verschlechterung) nach oben. Der schwarze Endbalken zeigt die
Netto-Median-Bilanz; die rote Linie markiert Net-Zero. Sichtbar wird der
Strukturwandel über die Szenarien: in C (optimistisch) gewinnt Schicht 3
(Folgewirkungen, −12,6 Gt) deutlich an Gewicht und der Rebound-Verlust
schrumpft, während in S (Stresstest) der hohe Rebound einen großen Teil der
direkten Reduktion zunichtemacht.

## Figure 4 — Exceedance-Kurven
**Datei:** `Figure4_Exceedance.png` / `.svg`

Empirische kumulierte Verteilungsfunktionen P(X ≤ x) der Netto-Bilanz je
Szenario. Die Schwellen markieren Net-Zero (−57,7 Gt, rot gestrichelt) und den
Klima-positiv-Pfad (−34,6 Gt = 60 % der Baseline von 57,7 Gt, blau gepunktet). Die eingebettete
Tabelle gibt die Zielerreichungs-Wahrscheinlichkeiten an:

| Szenario | P(klima-positiv) | P(Net-Zero) |
|---|---|---|
| S · Stresstest 50 % | 0,0 % | 0,0 % |
| A · konservativ | 0,0 % | 0,0 % |
| B · Erwartungswert | 23,7 % | 0,0 % |
| C · optimistisch | 99,1 % | 3,2 % |

Diese Übersetzung der Verteilung in Entscheidungs-Wahrscheinlichkeiten adressiert
direkt die Frage der Robustheit: Im Erwartungswert-Szenario B wird der
Klima-positiv-Pfad nur mit 23,7 % erreicht, unter optimistischen Annahmen (C) mit
99,1 %. Vollständiges Net-Zero bleibt auch dort unwahrscheinlich (3,2 %).

## Figure 5 — Konvergenzdiagnose
**Datei:** `Figure5_Convergence.png` / `.svg`

Laufender Median (durchgezogen) und laufendes 90 %-Konfidenzintervall
(schattiert) als Funktion der Iterationszahl (log-Skala) je Szenario. Die
schwarze gestrichelte Linie zeigt den finalen Median bei n = 10 000. Median und
KI-Grenzen stabilisieren sich in allen Szenarien ab ca. 1 000–2 000 Iterationen;
die gewählte Stichprobengröße n = 10 000 liegt deutlich oberhalb der
Konvergenzschwelle und belegt die numerische Stabilität der berichteten
Kennzahlen (Reproduzierbarkeit über seed = 42).

---

### Reproduktion
```
cd studies/CO2_BILANZ_2026-05-28
python monte_carlo.py            # Kennzahlen-Report (Single Source of Truth)
python figure_monte_carlo.py     # Figure 1
python peer_review_figures.py    # Figures 2–5 + CSV-Tabellen
```
