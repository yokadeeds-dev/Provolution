# Corrigendum: further CO₂ items checked, layers 2 and 3 cleaned (canon version update 2026-12-21)

**Date:** 2026-12-21
**Affected documents:**
- `manuscript/MANUSCRIPT_DRAFT_v0.1.md` (EN) + `manuscript/MANUSCRIPT_DRAFT_v0.1_BLIND.md` (blind submission)
- `canon/de/MANUSKRIPT_DRAFT_v0.1.md` (DE version)
- `manuscript/COVER_LETTER_EarthSystemGovernance.md`
- `canon/en/CORRIGENDUM_2026-12-20_INDIRECT_DOMAINS.md` (its totals are superseded by this document; its lever values remain valid)

> The submitted manuscript body stays a frozen snapshot. Authoritative values: [`canon/STATUS.md`](../STATUS.md) and `canon/data/*.yaml`. Decision record: [`DEC_2026-12-21_co2_posten_vorschlag`](../decisions/DEC_2026-12-21_co2_posten_vorschlag.md) (option A).

## 1. What changed

| Item | Before | Now | Reason |
|---|---:|---:|---|
| B07 circular economy | −23.0 | **−3.7** | The source (Ellen MacArthur Foundation 2019) gives 45% as the share of emissions from producing goods, not as a reduction. Its figure for circular strategies in cement, steel, plastics and aluminium is 3.7 Gt CO₂ in 2050. |
| Domain B total | −14.6 | **−9.8** | The earlier overlap deduction was never calculated. B09 (material-flow tracking) acts indirectly; the B10 value is avoided landfill methane, which the CH₄ layer already counts. |
| J01 circular buildings | −3.0 | **not evidenced** | Larger than all embodied emissions from cement and steel in buildings (about 2.2 Gt: 18% of 12 Gt CO₂-eq in 2019, IPCC AR6 WGIII ch. 9). Overlaps B07 and C11. |
| I34 light commercial vehicles | −0.3 | **not evidenced** | Arithmetic error in the stub (10% of I33 at −1.0 is −0.1); I33 itself has no derivation. |
| C-2026-008 precision fermentation + hemp cascade | −3.0 | **not evidenced** | −2.0 exceeds the emissions of the entire dairy cattle sector (1,711.8 Mt CO₂-eq in 2015, FAO/GDP 2018); mostly methane, already counted in the CH₄ layer. |
| Soft avoidance | −28.5 | **removed** | No derivation since January 2026; it entered only the headline total, not the net result. |
| Layer 2 (cascades), net model | −3.2 / −6.0 / −8.0 | **−0.5 / −0.9 / −1.25** | Items that duplicate layer 1 or had no calculation removed; kept: container shipping, agrochemical supply chains, plastic incineration. |
| Layer 3 (follow-on effects), net model | −2.7 / −7.6 / −12.6 | **0** | Unsourced areas, conversion of money into CO₂, and a second count of the education domain E. |

"Not evidenced" levers stay listed with their concept; their CO₂ value is `null` in `co2_master.yaml` and they are not summed.

## 2. Effect on the headline statements

| Item | Before | **Current** |
|---|---:|---:|
| CO₂ potential, layer 1 | −40.32 (69.9%) | **−29.22 (50.6%)** |
| Total CO₂ potential | −68.82 (119.3%) | **−29.22 (50.6%)** |
| Net CO₂, scenario B | −31.6 [−38.8, −25.1] (54.7%) | **−15.6 [−19.9, −11.7] (27.1%)** |
| Net CO₂, 50% implementation stress test | −8.5 (14.7%) | **−2.35 (4.1%)** |
| All greenhouse gases, gross | −52.17 | **−43.07** |
| All greenhouse gases, net, scenario B | −40.6 [−48.1, −33.9] (70.4%) | **−26.2 [−30.8, −22.0] (45.4%)** |

All values in Gt CO₂(eq)/yr; percentages relative to 57.7 Gt CO₂eq (2024). Lever count, domains and SEC-J scores are unchanged. All totals remain *screened potentials under stated assumptions*, **not forecasts**.

## 3. Known remaining issues

- Not checked yet: B08, B11, B12, B13, C11–C14, D15, D16 and I33. B11 and B12 have no section of their own in Band 4 v4.2.
- B07 (−3.7) is a 2050 value, not an average over 2025–2050; it is more likely too high than too low.
- The three remaining layer-2 items are taken from the balance study and have not been re-sourced.
- D17 hemp remains provisional (full text not read).

See `canon/LIMITATIONS.md` #16.
