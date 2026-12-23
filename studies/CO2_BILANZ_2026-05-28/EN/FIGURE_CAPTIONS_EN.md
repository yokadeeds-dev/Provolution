# Provolution CO₂ Budget — Figure Captions (submission-ready, EN)

Monte-Carlo uncertainty study, n = 10,000 iterations per scenario, seed = 42.
Data basis: `co2_master.yaml` v1.22 (layer 1 = −29.55 Gt, read live) + balance study §6, layers 2/3 cleaned. As of 2026-12-23 (`canon/decisions/DEC_2026-12-21_co2_posten_vorschlag.md`).
Global baseline: UNEP Emissions Gap Report 2025 (year 2024) = 57.7 Gt CO₂eq/yr; read live from `canon/data/co2_master.yaml`.

Scenarios:

| Code | Scenario | impl | rebound | Median (Gt CO₂eq/yr) | 90% CI | % baseline |
|---|---|---|---|---|---|---|
| **S** | stress test, 50% deployment | 50% | 30% | −2.46 | [−5.3, +0.1] | 4.3% |
| **A** | conservative-realistic | 70% | 20% | −11.7 | [−15.5, −8.2] | 20.3% |
| **B** | expected value (mid-realistic) | 75% | 15% | −15.8 | [−20.2, −11.9] | 27.4% |
| **C** | optimistic-realistic | 85% | 8% | −22.5 | [−27.4, −18.0] | 39.1% |

Negative values denote net reduction. All figures are reproducible from
`monte_carlo.py` (single source of truth); the figure scripts import that module
and hard-code no values.

---

## Figure 1 — Scenario distributions
**File:** `Figure1_Scenarios.png` / `.svg`

Violin plot of the full net-CO₂-budget distribution (n = 10,000) for the four
scenarios S/A/B/C. Overlaid per scenario: median (white dot), 50% interquartile
range (thick bar, p25–p75), and 90% confidence interval (thin whisker, p5–p95).
The red dashed line marks net-zero (−57.7 Gt CO₂eq/yr, full compensation of the
global baseline). Median labels give the share of the baseline. No scenario
reaches the net-zero threshold at the median. The climate-positive path
(60% or more) is not reached at the median either: scenario C is at 43%, scenario B at 31%.

## Figure 2 — Sensitivity analysis
**File:** `Figure2_Sensitivity.png` / `.svg` · Data: `variance_contributions_en.csv`

Fractional contribution of each input to the total variance of the net budget,
by scenario. Computed as a first-order covariance decomposition
Var(net) = Σᵢ Cov(Xᵢ, net), valid because the net budget is the exact sum of its
components; contributions sum to 100% per scenario (`sum_check` column). Layer 1
(direct leverage, coupled to the deployment rate) dominates the uncertainty in
all scenarios (96–116%, as of 2026-12-22). The **negative** rebound contribution (−27% to 0%) is
not an artefact: rebound is anti-correlated with net reduction and therefore
**dampens** the variance; its magnitude declines from scenario S (high rebound
rate) to C (low rate). Material bottlenecks and climate deterioration each
contribute < 5% except in scenario S (8%) — their additive input uncertainty is negligible against the
multiplicative deployment uncertainty.

## Figure 3 — Layer attribution (waterfall)
**File:** `Figure3_Waterfall.png` / `.svg`

Additive attribution of the net CO₂ budget across the model layers, per-layer
means. Reductions (Layer 1 direct, Layer 2 cascades, Layer 3 follow-on effects)
act downward; loss terms (rebound, material bottlenecks, climate deterioration)
act upward. The black terminal bar shows the net median budget; the red line
marks net-zero. Since 2026-12-21 Layer 3 is zero and
Layer 2 is small (−0.5 / −0.9 / −1.25 Gt), so the net budget rests almost
entirely on Layer 1. In S (stress test) the high rebound cancels a large share
of the direct reduction.

## Figure 4 — Exceedance curves
**File:** `Figure4_Exceedance.png` / `.svg`

Empirical cumulative distribution functions P(X ≤ x) of the net budget by
scenario. Thresholds mark net-zero (−57.7 Gt, red dashed) and the climate-positive
path (−34.6 Gt = 60% of the 57.7 Gt baseline, blue dotted). The embedded table reports the
target-attainment probabilities:

| Scenario | P(climate-positive) | P(net-zero) |
|---|---|---|
| S · stress test 50% | 0.0% | 0.0% |
| A · conservative | 0.0% | 0.0% |
| B · expected value | 0.0% | 0.0% |
| C · optimistic | 0.1% | 0.0% |

Translating the distribution into decision probabilities directly addresses
robustness: even under optimistic assumptions (C) the climate-positive path is
reached with a probability of only 0.1%, and net-zero in no scenario
(as of 2026-12-22).

## Figure 5 — Convergence diagnostic
**File:** `Figure5_Convergence.png` / `.svg`

Running median (solid) and running 90% confidence interval (shaded) as a function
of iteration count (log scale), by scenario. The black dashed line shows the
final median at n = 10,000. Median and CI bounds stabilise in all scenarios from
roughly 1,000–2,000 iterations; the chosen sample size n = 10,000 lies well above
the convergence threshold, confirming the numerical stability of the reported
statistics (reproducible via seed = 42).

---

### Reproduction
```
cd studies/CO2_BILANZ_2026-05-28
python monte_carlo.py     # citable statistics (single source of truth)
python figures_en.py      # English Figures 1–5 + CSV tables → EN/
```
