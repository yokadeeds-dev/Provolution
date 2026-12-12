# Corrigendum: Global Emissions Baseline 55 → 57.7 Gt CO₂eq/yr (Canon v2.3 + version update 2026-12-12)

**Date:** 2026-12-12
**Affected documents:**
- `manuscript/MANUSCRIPT_DRAFT_v0.1.md` (EN) + `manuscript/MANUSCRIPT_DRAFT_v0.1_BLIND.md` (blind submission)
- `canon/de/MANUSKRIPT_DRAFT_v0.1.md` (DE version)
- `manuscript/COVER_LETTER_EarthSystemGovernance.md`
- `canon/en/CORRIGENDUM_2026-10-14.md` (its percentage figures refer to the 55 Gt baseline and are superseded by this document)

> **Companion to `CORRIGENDUM_2026-10-14.md`.** That corrigendum recorded the values of Canon v2.3 on a 55 Gt baseline. The present corrigendum records the version update of the **reference baseline** from 55 to 57.7 Gt CO₂eq/yr. **No mitigation value changed.** Only the percentages relative to global emissions changed. The submitted manuscript body stays a frozen snapshot; authoritative values are maintained in [`canon/STATUS.md`](../STATUS.md) and `canon/data/*.yaml`. Decision record: [`canon/decisions/DEC_2026-12-12_baseline_global_emissions.md`](../decisions/DEC_2026-12-12_baseline_global_emissions.md) (Option A).

---

## 1. What changed

The submitted manuscript uses "approximately 55 Gt/year [1]" as global CO₂-equivalent emissions (§1, §3 zero-point, §5.1, Conclusion). Reference [1] (IPCC AR6 WGIII) does not support that figure as stated. The canon now uses **57.7 Gt CO₂eq/yr (2024), UNEP Emissions Gap Report 2025**, with source, year and URL in `canon/data/co2_master.yaml` (`validation.global_emissions_baseline*`), checked by `_tools/spec_consistency_audit.py`.

## 2. Effect on the headline statements

All absolute values are unchanged (−57.05 / −85.55 / −42.2 / −14.3 / −51.2 Gt). The shares change:

| Item | on 55 Gt (Corrigendum 2026-10-14) | **on 57.7 Gt (this corrigendum)** |
|---|---:|---:|
| CO₂ hard potential, Layer 1 (−57.05) | 103.7 % | **98.9 %** |
| Total CO₂ potential, hard + avoided (−85.55) | 155.5 % | **148.3 %** |
| Realistic net CO₂, Scenario B (−42.2) | 76.7 % | **73.1 %** |
| 50 % implementation stress test (−14.3) | 26.0 % | **24.8 %** |
| all-GHG net, Scenario B (−51.2) | 93.1 % | **88.7 %** |

Source of the right-hand column: `canon/decisions/DEC_2026-12-12_baseline_global_emissions.md` and `studies/CO2_BILANZ_2026-05-28/percentiles.csv`.

## 3. Consequence for the submitted manuscript v0.1

The v0.1 statements "105% of 55 Gt baseline" (§5, results summary) and "exceeding current global emissions of 55 Gt/year (105%)" (Conclusion) are superseded twice: by Corrigendum 2026-10-14 (value −58.0 → −57.05) and by the present one (baseline 55 → 57.7). On the current canon, **Layer 1 alone no longer exceeds global emissions (98.9 %)**. "Net-negative through active sequestration" holds only for the total potential including avoided emissions (148.3 %), and for the all-GHG gross value (−68.90 Gt, 119.4 %).

Note also: Layer 1 is CO₂-based while the baseline is all-GHG (CO₂eq). The comparison mixes metrics, as already stated in `canon/STATUS.md` §2.

### Superseded statements (citation hygiene)

- **"approximately 55 Gt/year [1]"**, **"105%"**, **"exceeding current global emissions"** → superseded by the values above.
- All totals remain *screened technical/systemic potentials under stated assumptions*, **not forecasts**.
