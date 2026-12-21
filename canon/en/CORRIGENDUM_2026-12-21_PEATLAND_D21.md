# Corrigendum: peatland protection and rewetting added as lever D21 (canon version update 2026-12-21)

**Date:** 2026-12-21
**Affected documents:**
- `manuscript/MANUSCRIPT_DRAFT_v0.1.md` (EN) + `manuscript/MANUSCRIPT_DRAFT_v0.1_BLIND.md` (blind submission)
- `canon/de/MANUSKRIPT_DRAFT_v0.1.md` (DE version)
- `canon/en/CORRIGENDUM_2026-12-21_POWER_CAP_C11.md` and `canon/en/CORRIGENDUM_2026-12-21_DEFORESTATION_D16.md` (their totals are superseded by this document; their lever values remain valid except D16)

> The submitted manuscript body stays a frozen snapshot. Authoritative values: [`canon/STATUS.md`](../STATUS.md) and `canon/data/*.yaml`. Decision record: [`DEC_2026-12-21_moorschutz_d21`](../decisions/DEC_2026-12-21_moorschutz_d21.md). Assessment: [`PS_U_REPORT_D20_D21_2026-12-21`](../../studies/AUTO_INTEGRATE_AUDIT_2026-12-21/PS_U_REPORT_D20_D21_2026-12-21.md).

## 1. What changed

| Item | Before | Now | Reason |
|---|---:|---:|---|
| D21 peatland protection and rewetting (new) | – | **−1.072** | Peatlands were on the original lever list (November 2025) and were lost in the 2026 canon transition. Griscom et al. 2017, SI Table S4, cost-effective < USD 100/t, reference year 2030: avoided peatland impacts 0.678 (90% of the 0.754 Gt maximum) + peatland restoration 0.394. Avoided emissions only; Griscom et al. omit sequestration on restored peat because of methane. |
| D16 CO₂ sinks | −3.762 | **−3.368** | Peatland restoration (0.394) moved from D16 to D21. D16 is now reforestation 3.037 + biochar 0.331. |
| Domain D total | −6.83 | **−7.51** | Only peatland protection (0.678) is new to the sum. No overlap with D20: Griscom et al. exclude peat forests from avoided forest conversion (SI Table S2). |

The frequently cited "~2 Gt" for peatlands is today's emission from drained peat (Leifeld & Menichetti 2018: 1.91 [0.31–3.38] Gt CO₂e/yr), not the lever's mitigation potential.

## 2. Effect on the headline statements

| Item | Before | **Current** |
|---|---:|---:|
| CO₂ potential, layer 1 = total CO₂ potential | −29.62 (51.3%) | **−30.30 (52.5%)** |
| Net CO₂, scenario B | −15.9 [−20.2, −11.9] (27.5%) | **−16.3 [−20.7, −12.3] (28.3%)** |
| Net CO₂, 50% implementation stress test | −2.49 (4.3%) | **−2.72 (4.7%)** |
| All greenhouse gases, gross | −43.47 | **−44.15** |
| All greenhouse gases, net, scenario B | −26.4 [−31.1, −22.2] (45.8%) | **−26.9 [−31.6, −22.5] (46.6%)** |
| Levers in the canon | 50 | **51** |

All values in Gt CO₂(eq)/yr; percentages relative to 57.7 Gt CO₂eq (2024). SEC-J scores are unchanged; D21 has not been scored (S not evidenced). All totals remain *screened potentials under stated assumptions*, **not forecasts**.

## 3. Known remaining issues

- Rewetting changes methane and nitrous oxide fluxes. A rough own estimate (18.9 Mha, emission factors from Günther et al. 2020, Table 2) gives +0.058 CH₄ and −0.034 N₂O, net +0.024 Gt CO₂e/yr. It is not yet in the gas layer.
- Griscom et al. give values for 2030; the canon horizon is 2025–2050.
- Land competition between hemp (D17), reforestation (D16), forest protection (D20) and rewetted peat (D21) is not modelled.

See `canon/LIMITATIONS.md` #16.
