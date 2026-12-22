"""
Provolution CO2-Bilanz · Monte-Carlo-Simulation
================================================

Aktion: PF-Report v1.0.1 E4-Datenlage-Adressierung
        (Monte-Carlo-Unsicherheits-Propagation auf 3 Szenarien + 50%-Stresstest)

Datum: 2026-05-28
Methodik: 10000 Iterationen, seed=42 für Reproduzierbarkeit
Quelle der Eingangsverteilungen: co2_master.yaml v1.2 + Bilanz-Studie §6
"""

import sys

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")

import numpy as np

np.random.seed(42)

# ─────────────────────────────────────────────────────────────────────────────
# EINGANGS-VERTEILUNGEN
# ─────────────────────────────────────────────────────────────────────────────

# Schicht 1: Direkte Hebel-Wirkung (Brutto, Domain A-K + Communities)
# Quelle: co2_master.yaml gesamt.reduktion_hart — seit 2026-10-14 direkt aus der YAML gelesen
# (vorher hartkodiert -58.6; v1.7 D18-Drift-Resolution → -57.05). Anti-Drift: keine Kopie mehr.


def _co2_master():
    import os
    import yaml
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "canon", "data", "co2_master.yaml")
    with open(path, encoding="utf-8") as f:
        return yaml.safe_load(f)


S1_BRUTTO_MEAN = float(_co2_master()["gesamt"]["reduktion_hart"])  # Gt CO2eq/yr
GLOBAL_EMISSIONS = float(_co2_master()["validation"]["global_emissions_baseline"])  # Gt CO2eq/yr, live aus der YAML (UNEP 2024, DEC 2026-12-12)
S1_BRUTTO_UNCERTAINTY = 0.10  # ±10% Methodik-Unsicherheit (YAML validation_approach)

# Schicht 2: Kaskaden (Vermeidung Material-Vorketten, Klimaanlagen etc.)
# Quelle: Bilanz-Studie §3.10, bereinigt 2026-12-21 (DEC_2026-12-21_co2_posten_vorschlag §5, Option A):
# nur noch 3.4 Containerschiffe + 3.6 Agrochemie-Vorketten + 3.7 Plastik-Verbrennung.
# Gestrichen als doppelt oder ohne Rechnung: 3.1, 3.2, 3.3, 3.5, 3.8, 3.9.
# Bis 2026-12-20: -3.2 / -6.0 / -8.0
S2_KONSERV = -0.5
S2_MITTEL = -0.9
S2_OPTIMIST = -1.25

# Schicht 3: Folgewirkungen (Wald, Mikroklima, Gesundheit, Verhalten)
# Quelle: Bilanz-Studie §4.6; seit 2026-12-21 = 0 (DEC_2026-12-21_co2_posten_vorschlag §5):
# 4.1/4.2 ohne Quelle, 4.3/4.5 rechnen Geld in CO2 um, 4.4 zählt Domäne E doppelt.
# Bis 2026-12-20: -2.7 / -7.6 / -12.6
S3_KONSERV = 0.0
S3_MITTEL = 0.0
S3_OPTIMIST = 0.0

# Verluste-Parameter (positiv = entgegen Reduktion)
# Quelle: Bilanz-Studie §5
ENGPAESSE_KONSERV = 3.0
ENGPAESSE_MITTEL = 2.0
ENGPAESSE_OPTIMIST = 1.0

KLIMA_VERSCHL_KONSERV = 2.0
KLIMA_VERSCHL_MITTEL = 1.5
KLIMA_VERSCHL_OPTIMIST = 0.5

# ─────────────────────────────────────────────────────────────────────────────
# SIMULATION
# ─────────────────────────────────────────────────────────────────────────────


def simulate_szenario(impl_mean, rebound_mean, s2_mean, s3_mean,
                      engpaesse_mean, klima_verschl_mean, n=10000,
                      rebound_base_share=1.0):
    """Monte-Carlo-Simulation eines Szenarios.

    Parameter:
        impl_mean: erwartete Umsetzungsrate (0..1)
        rebound_mean: erwartete Rebound-Rate (0..1)
        s2_mean: erwarteter Schicht-2-Wert (Gt, negativ)
        s3_mean: erwarteter Schicht-3-Wert (Gt, negativ)
        engpaesse_mean: erwartete Material-Engpässe (Gt, positiv = Verlust)
        klima_verschl_mean: erwartete klimatische Verschlechterung (Gt, positiv)
        n: Anzahl Iterationen
        rebound_base_share: Anteil von Schicht 1, auf den Rebound wirkt (1.0 = Headline-
            Methodik; < 1.0 = Senken-Variante, siehe SENKEN-SENSITIVITÄT unten).
            Ändert keine Zufallsziehungen → gleiche Draws, nur der Rebound-Term variiert.
    """
    # Implementations-Rate: Normalverteilung um Mean, ±5%
    impl = np.clip(np.random.normal(impl_mean, 0.05, n), 0, 1)

    # Schicht 1: Brutto-Reduktion ±10%, skaliert mit impl
    s1 = np.random.normal(S1_BRUTTO_MEAN,
                          abs(S1_BRUTTO_MEAN * S1_BRUTTO_UNCERTAINTY),
                          n) * impl

    # Schicht 2: Bandbreite konservativ-optimistisch, zentriert um s2_mean
    s2 = np.random.normal(s2_mean, abs(s2_mean) * 0.20, n) * impl

    # Schicht 3: ähnlich, aber mit mehr Unsicherheit
    s3 = np.random.normal(s3_mean, abs(s3_mean) * 0.30, n) * impl

    # Rebound: ±3%, Skalierung auf S1+S2
    rebound = np.clip(np.random.normal(rebound_mean, 0.03, n), 0, 0.5)
    verluste_rebound = -(s1 * rebound_base_share + s2) * rebound  # positiv (Verlust)

    # Material-Engpässe: ±0.5 Gt um mean
    verluste_engpaesse = np.random.normal(engpaesse_mean, 0.5, n)

    # Klimatische Verschlechterung: ±0.3 Gt um mean
    verluste_klima = np.random.normal(klima_verschl_mean, 0.3, n)

    # Netto-Bilanz
    netto = s1 + s2 + s3 + verluste_rebound + verluste_engpaesse + verluste_klima

    return {
        "netto": netto,
        "s1": s1, "s2": s2, "s3": s3,
        "rebound": verluste_rebound,
        "engpaesse": verluste_engpaesse,
        "klima": verluste_klima,
    }


# ─────────────────────────────────────────────────────────────────────────────
# SZENARIEN
# ─────────────────────────────────────────────────────────────────────────────

szenarios = {
    "A · konservativ-realistisch": {
        "impl": 0.70, "rebound": 0.20,
        "s2": S2_KONSERV, "s3": S3_KONSERV,
        "engpaesse": ENGPAESSE_KONSERV, "klima": KLIMA_VERSCHL_KONSERV,
    },
    "B · mittel-realistisch (Erwartungswert)": {
        "impl": 0.75, "rebound": 0.15,
        "s2": S2_MITTEL, "s3": S3_MITTEL,
        "engpaesse": ENGPAESSE_MITTEL, "klima": KLIMA_VERSCHL_MITTEL,
    },
    "C · optimistisch-realistisch": {
        "impl": 0.85, "rebound": 0.08,
        "s2": S2_OPTIMIST, "s3": S3_OPTIMIST,
        "engpaesse": ENGPAESSE_OPTIMIST, "klima": KLIMA_VERSCHL_OPTIMIST,
    },
    "S · Stresstest 50%-Umsetzung (PF-E7-Adressierung)": {
        "impl": 0.50, "rebound": 0.30,
        "s2": S2_KONSERV, "s3": S3_KONSERV,
        "engpaesse": 5.0, "klima": 3.0,
    },
}

# ─────────────────────────────────────────────────────────────────────────────
# AUSFÜHRUNG + AUSGABE
# ─────────────────────────────────────────────────────────────────────────────

print("=" * 78)
print("PROVOLUTION CO2-BILANZ · MONTE-CARLO-SIMULATION")
print("=" * 78)
print(f"N=10000 Iterationen pro Szenario · seed=42")
print(f"Brutto Schicht 1: {S1_BRUTTO_MEAN} ±{abs(S1_BRUTTO_MEAN*S1_BRUTTO_UNCERTAINTY):.1f} Gt CO2eq/yr")
print(f"Quelle: co2_master.yaml (gesamt.reduktion_hart, live gelesen) + Bilanz-Studie §6")
print()

results = {}
for name, params in szenarios.items():
    r = simulate_szenario(
        params["impl"], params["rebound"],
        params["s2"], params["s3"],
        params["engpaesse"], params["klima"],
    )
    netto = r["netto"]
    p5, p25, p50, p75, p95 = np.percentile(netto, [5, 25, 50, 75, 95])
    mean = np.mean(netto)
    std = np.std(netto)

    results[name] = {
        "mean": mean, "std": std,
        "p5": p5, "p25": p25, "p50": p50, "p75": p75, "p95": p95,
    }

    print("─" * 78)
    print(f"{name}")
    print(f"  Parameter: impl={params['impl']:.0%}, rebound={params['rebound']:.0%}, "
          f"engpässe={params['engpaesse']:.1f} Gt, klima={params['klima']:.1f} Gt")
    print(f"  Mittelwert: {mean:+.1f} Gt CO2eq/yr (Standardabweichung ±{std:.1f})")
    print(f"  Median:     {p50:+.1f} Gt CO2eq/yr")
    print(f"  90% KI:     [{p5:+.1f}, {p95:+.1f}] Gt CO2eq/yr")
    print(f"  50% IQR:    [{p25:+.1f}, {p75:+.1f}] Gt CO2eq/yr")
    print()

# ─────────────────────────────────────────────────────────────────────────────
# ZUSAMMENFASSUNG
# ─────────────────────────────────────────────────────────────────────────────

print("=" * 78)
print("ZUSAMMENFASSUNG · ZITIERBARE KERNZAHLEN")
print("=" * 78)
print()
print(f"{'Szenario':<48} {'Median':>10} {'90% KI':>22}")
print("─" * 78)
for name, r in results.items():
    short_name = name.split("·")[0].strip()
    ki = f"[{r['p5']:+.1f}, {r['p95']:+.1f}]"
    print(f"{name:<48} {r['p50']:+10.1f} {ki:>22}")
print()

# Globaler Kontext
print(f"Globale Baseline (UNEP EGR 2025, 2024; live aus co2_master.yaml): {GLOBAL_EMISSIONS} Gt CO2eq/yr")
print()
print(f"{'Szenario':<48} {'% Baseline':>12}")
print("─" * 78)
for name, r in results.items():
    anteil = -r["p50"] / GLOBAL_EMISSIONS * 100
    status = "Net-Zero erreicht" if anteil >= 95 else "Klima-positiv-Pfad" if anteil >= 60 else "Teil-Reduktion"
    print(f"{name:<48} {anteil:>10.1f}%  ({status})")
print()
print(f"PF-Report E4-Adressierung: Monte-Carlo-Propagation auf 3 Hauptszenarien + Stresstest ✓")
print(f"PF-Report E7-Adressierung: Stresstest 50%-Umsetzung als 4. Szenario ✓")

# ─────────────────────────────────────────────────────────────────────────────
# SENKEN-SENSITIVITÄT (2026-10-14, DEC_2026-10-14_overlap_matrix_ghg_point)
# Senken (Boden D15∪D16 netto, Agroforst D14, Blue Carbon K01–K04) haben keinen Effizienz-Rebound.
# Headline bleibt die konservative Methodik (Rebound auf ganze Schicht 1); diese
# Variante quantifiziert den Effekt. Senken-Netto aus den YAML-SSoT-Dateien, nicht hartkodiert.
# ─────────────────────────────────────────────────────────────────────────────


def _sink_net_gt():
    import os
    import yaml
    data = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "canon", "data")
    with open(os.path.join(data, "co2_master.yaml"), encoding="utf-8") as f:
        co2 = yaml.safe_load(f)
    with open(os.path.join(data, "overlap_matrix.yaml"), encoding="utf-8") as f:
        ovl = yaml.safe_load(f)
    soil = ovl["lever_overlaps"]["D_food_land"]["net"]       # D15∪D16 nach Overlap-Bereinigung
    marine = abs(co2["domains"]["K_marine"]["total"])        # K01–K04
    trees = abs(co2["domains"]["D_food_land"]["apps"]["D14_agroforst"])  # Bäume im Acker, seit 2026-12-22
    return soil + trees + marine


SINK_NET = _sink_net_gt()
SINK_SHARE = SINK_NET / abs(S1_BRUTTO_MEAN)

np.random.seed(42)  # identische Draws wie oben → nur der Rebound-Term unterscheidet sich
results_sink = {}
for name, params in szenarios.items():
    r = simulate_szenario(
        params["impl"], params["rebound"],
        params["s2"], params["s3"],
        params["engpaesse"], params["klima"],
        rebound_base_share=1.0 - SINK_SHARE,
    )
    results_sink[name] = float(np.percentile(r["netto"], 50))

print()
print("=" * 78)
print("SENKEN-SENSITIVITÄT · Rebound ohne Senken (Boden D15∪D16 + Agroforst D14 + Blue Carbon K)")
print("=" * 78)
print(f"Senken-Netto: {SINK_NET:.1f} Gt = {SINK_SHARE:.1%} von Schicht 1 (aus co2_master + overlap_matrix)")
print(f"{'Szenario':<48} {'Headline':>10} {'ohne Senken':>12} {'Δ':>7}")
print("─" * 78)
for name in szenarios:
    h, v = results[name]["p50"], results_sink[name]
    print(f"{name:<48} {h:+10.1f} {v:+12.1f} {v - h:+7.1f}")
print()
print("Headline-Werte bleiben die konservative Methodik (Rebound auf ganze Schicht 1).")
