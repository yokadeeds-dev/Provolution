# Corrigendum: coastal levers K01 mangroves, −0.60 → −0.16 Gt, and K02 seagrass, −0.26 → −0.13 Gt (canon version update 2026-12-27)

**Date:** 2026-12-27
**Affected documents:**
- `manuscript/MANUSCRIPT_DRAFT_v0.1.md` (EN) + `manuscript/MANUSCRIPT_DRAFT_v0.1_BLIND.md` (blind submission)
- `canon/de/MANUSKRIPT_DRAFT_v0.1.md` (DE version)
- `canon/en/CORRIGENDUM_2026-12-27_I33_D21.md` and earlier (their totals are superseded; their individual values remain valid, except K01 and K02)

> The submitted manuscript body stays a frozen snapshot. Authoritative values: [`canon/STATUS.md`](../STATUS.md) and `canon/data/*.yaml`. Decision record: [`DEC_2026-12-27_kuesten_hebel`](../decisions/DEC_2026-12-27_kuesten_hebel.md).

## 1. What changed

- **K01 mangroves** included restoration of 8.5 Mha, an area without a source. It now uses the mapped area: 0.61 Mha of mangroves deforested between 1996 and 2016, excluding eroded and built-up sites ([Song et al. 2023](https://doi.org/10.1038/s41467-023-36477-1)). Protection (0.13) and the rate per hectare ([Griscom et al. 2017](https://doi.org/10.1073/pnas.1710465114)) are unchanged. K01 is now −0.16 Gt/yr.
- **K02 seagrass** counts protection only (−0.13 Gt/yr). The 10 Mha for restoration had no source, and restoration costs about 2,400 USD/t.
- The larger restoration areas are kept as a range (0 to −0.56 Gt/yr) in `canon/data/zu_pruefen.yaml`. They are not summed.

## 2. Effect on the headline statements

| Item | Before | **Current** |
|---|---:|---:|
| CO₂ potential, layer 1 = total CO₂ potential | −29.09 (50.4%) | **−28.52 (49.4%)** |
| Net CO₂, scenario B | −15.54 [−19.8, −11.7] (26.9%) | **−15.18 [−19.4, −11.4] (26.3%)** |
| Net CO₂, 50% implementation stress test | −2.30 (4.0%) | **−2.10 (3.6%)** |
| All greenhouse gases, gross | −35.03 | **−34.46** |
| All greenhouse gases, net, scenario B | −19.9 [−24.2, −15.9] (34.4%) | **−19.5 [−23.8, −15.6] (33.8%)** |
| Levers in the canon | 61 | 61 |

All values in Gt CO₂(eq)/yr; percentages relative to 57.7 Gt CO₂eq (2024). All totals remain *screened potentials under stated assumptions*, **not forecasts**.

## 3. Known remaining issues

- Mangrove protection (0.13) assumes a loss rate of 0.7% per year. Newer maps show a net loss of about 0.14% per year, so the value may be too high.
- Costs differ between sources: the Blue Carbon Cost Tool lists seagrass protection at about 2,370 USD/t, Griscom et al. treat 90% of it as cost-effective.
- Mangrove losses before 1996 are not mapped in the source, so the restorable area may be larger.
