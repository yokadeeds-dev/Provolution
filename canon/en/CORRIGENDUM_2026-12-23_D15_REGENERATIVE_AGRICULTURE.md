# Corrigendum: D15 regenerative agriculture derived, −4.0 → −0.372 Gt, now counted in addition (canon version update 2026-12-23)

**Date:** 2026-12-23
**Affected documents:**
- `manuscript/MANUSCRIPT_DRAFT_v0.1.md` (EN) + `manuscript/MANUSCRIPT_DRAFT_v0.1_BLIND.md` (blind submission)
- `canon/de/MANUSKRIPT_DRAFT_v0.1.md` (DE version)
- `canon/en/CORRIGENDUM_2026-12-23_I43_AVIATION.md` and earlier (their totals are superseded; their individual values remain valid, except D15)

> The submitted manuscript body stays a frozen snapshot. Authoritative values: [`canon/STATUS.md`](../STATUS.md) and `canon/data/*.yaml`. Decision record: [`DEC_2026-12-23_d15_regenerative_landwirtschaft`](../decisions/DEC_2026-12-23_d15_regenerative_landwirtschaft.md).

## 1. What changed

**D15 regenerative agriculture** was listed at −4.0 Gt/yr without a derivation and was fully offset against D16. It is now −0.372 Gt/yr (range −0.04 to −0.46) for cover crops only: Griscom et al. 2017, SI Table S4, "Conservation Agriculture", <100 USD/t CO₂e, 2030. No-till is excluded, as in the source. Because D16 now consists of reforestation and biochar only, D15 no longer overlaps with it and counts in addition.

## 2. Effect on the headline statements

| Item | Before | **Current** |
|---|---:|---:|
| CO₂ potential, layer 1 = total CO₂ potential | −29.55 (51.2%) | **−29.92 (51.9%)** |
| Net CO₂, scenario B | −15.83 [−20.2, −11.9] (27.4%) | **−16.07 [−20.4, −12.1] (27.8%)** |
| Net CO₂, 50% implementation stress test | −2.46 (4.3%) | **−2.59 (4.5%)** |
| All greenhouse gases, gross | −35.52 | **−35.89** |
| All greenhouse gases, net, scenario B | −20.2 [−24.6, −16.2] (35.0%) | **−20.4 [−24.9, −16.4] (35.4%)** |
| Levers in the canon | 60 | 60 |

All values in Gt CO₂(eq)/yr; percentages relative to 57.7 Gt CO₂eq (2024). All totals remain *screened potentials under stated assumptions*, **not forecasts**.

> The totals above are superseded by [`CORRIGENDUM_2026-12-23_D16_FOREST_BIOCHAR.md`](CORRIGENDUM_2026-12-23_D16_FOREST_BIOCHAR.md).

## 3. Known remaining issues

- The carbon gain per hectare is disputed: [Chaplot & Smith 2023](https://doi.org/10.1111/gcb.16917) report 0.03 instead of 0.32 t C/ha/yr; [Poeplau et al. 2024](https://doi.org/10.1111/gcb.17128) reject their study selection.
- N₂O from cover crops is not deducted. Soil carbon gains saturate and are reversible.
- Further soil carbon on cropland and grazing land (0 to −1.43 Gt) is listed as an unverified forecast in `canon/data/zu_pruefen.yaml` and is not summed.
