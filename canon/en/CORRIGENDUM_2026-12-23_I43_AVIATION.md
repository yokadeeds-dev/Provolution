# Corrigendum: new lever I43 efficient aviation, −0.12 Gt (canon version update 2026-12-23)

**Date:** 2026-12-23
**Affected documents:**
- `manuscript/MANUSCRIPT_DRAFT_v0.1.md` (EN) + `manuscript/MANUSCRIPT_DRAFT_v0.1_BLIND.md` (blind submission)
- `canon/de/MANUSKRIPT_DRAFT_v0.1.md` (DE version)
- `canon/en/CORRIGENDUM_2026-12-23_I42_SHIPPING.md` and earlier (their totals are superseded; their individual values remain valid)

> The submitted manuscript body stays a frozen snapshot. Authoritative values: [`canon/STATUS.md`](../STATUS.md) and `canon/data/*.yaml`. Decision record: [`DEC_2026-12-23_i43_luftverkehr`](../decisions/DEC_2026-12-23_i43_luftverkehr.md).

## 1. What changed

**I43 efficient aviation** is a new lever at −0.12 Gt/yr (range −0.10 to −0.32): most efficient aircraft per route, fuller flights, better flight management and new aircraft. IPCC AR6 WGIII (Chapter 12, Supplementary Material) reports 0.12 to 0.32 Gt excluding biofuels and describes the underlying assumptions as not very well documented. The canon therefore counts the lower bound.

## 2. Effect on the headline statements

| Item | Before | **Current** |
|---|---:|---:|
| CO₂ potential, layer 1 = total CO₂ potential | −29.43 (51.0%) | **−29.55 (51.2%)** |
| Net CO₂, scenario B | −15.75 [−20.1, −11.8] (27.3%) | **−15.83 [−20.2, −11.9] (27.4%)** |
| Net CO₂, 50% implementation stress test | −2.42 (4.2%) | **−2.46 (4.3%)** |
| All greenhouse gases, gross | −35.40 | **−35.52** |
| All greenhouse gases, net, scenario B | −20.1 [−24.5, −16.1] (34.8%) | **−20.2 [−24.6, −16.2] (35.0%)** |
| Levers in the canon | 59 | **60** |

All values in Gt CO₂(eq)/yr; percentages relative to 57.7 Gt CO₂eq (2024). All totals remain *screened potentials under stated assumptions*, **not forecasts**.

> The totals above are superseded by [`CORRIGENDUM_2026-12-23_D15_REGENERATIVE_AGRICULTURE.md`](CORRIGENDUM_2026-12-23_D15_REGENERATIVE_AGRICULTURE.md).

## 3. Known remaining issues

- Counting the lower bound is a Provolution choice.
- Growing air traffic can offset the saving.
- Reduced flying, contrail avoidance and e-kerosene are listed as unverified forecasts in `canon/data/zu_pruefen.yaml` and are not summed.
- SEC-J is not rated for I43.
