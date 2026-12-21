# Corrigendum: halting deforestation added as lever D20, D16 derived from Griscom et al. 2017 (canon version update 2026-12-21)

**Date:** 2026-12-21
**Affected documents:**
- `manuscript/MANUSCRIPT_DRAFT_v0.1.md` (EN) + `manuscript/MANUSCRIPT_DRAFT_v0.1_BLIND.md` (blind submission)
- `canon/de/MANUSKRIPT_DRAFT_v0.1.md` (DE version)
- `canon/en/CORRIGENDUM_2026-12-21_FURTHER_CO2_ITEMS.md` (its totals are superseded by this document; its lever values remain valid)

> The submitted manuscript body stays a frozen snapshot. Authoritative values: [`canon/STATUS.md`](../STATUS.md) and `canon/data/*.yaml`. Decision record: [`DEC_2026-12-21_entwaldungsstopp_d16`](../decisions/DEC_2026-12-21_entwaldungsstopp_d16.md).

## 1. What changed

| Item | Before | Now | Reason |
|---|---:|---:|---|
| D16 CO₂ sinks (soil) | −5.0 | **−3.762** | No derivation since January 2026. Band 4 describes D16 as reforestation, biochar and wetland restoration. Griscom et al. 2017 (SI Table S4, cost-effective < USD 100/t, reference year 2030): reforestation 3.037 + biochar 0.331 + peatland restoration 0.394 Gt CO₂e/yr. Coastal wetlands are already in K01, K02, K04. |
| D20 halting deforestation (new) | – | **−2.897** | A gap search found no lever for avoided deforestation. Griscom et al. 2017, SI Table S4, avoided forest conversion, cost-effective level (80% of the 3.603 Gt maximum). Excludes mangroves, peatlands and managed forests, so no overlap with other pathways (SI Table S2). |
| Domain D total | −5.17 | **−6.83** | D15 (−4.0, not derived) is still not added on top of D16 (overlap deduction 4.0 unchanged). |

## 2. Effect on the headline statements

| Item | Before | **Current** |
|---|---:|---:|
| CO₂ potential, layer 1 = total CO₂ potential | −29.22 (50.6%) | **−30.88 (53.5%)** |
| Net CO₂, scenario B | −15.6 [−19.9, −11.7] (27.1%) | **−16.7 [−21.2, −12.6] (28.9%)** |
| Net CO₂, 50% implementation stress test | −2.35 (4.1%) | **−2.92 (5.1%)** |
| All greenhouse gases, gross | −43.07 | **−44.73** |
| All greenhouse gases, net, scenario B | −26.2 [−30.8, −22.0] (45.4%) | **−27.2 [−32.0, −22.8] (47.2%)** |
| Levers in the canon | 49 | **50** |

All values in Gt CO₂(eq)/yr; percentages relative to 57.7 Gt CO₂eq (2024). SEC-J scores are unchanged; D20 has not been scored. All totals remain *screened potentials under stated assumptions*, **not forecasts**.

## 3. Known remaining issues

- Griscom et al. give values for 2030; the canon horizon is 2025–2050.
- D15 regenerative agriculture still has no derivation.
- Further forest and peatland pathways from the same table (peatland protection 0.678, natural forest management 0.882, plantations 0.266, fire 0.127, woodfuel 0.110, grassland 0.035 Gt) are not included.
- Land competition between hemp (D17, 50 Mha), reforestation (D16) and forest protection (D20) is not modelled.

See `canon/LIMITATIONS.md` #16.
