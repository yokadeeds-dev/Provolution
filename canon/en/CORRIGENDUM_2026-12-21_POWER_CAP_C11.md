# Corrigendum: C11 renewable integration capped at the power sector (canon version update 2026-12-21)

**Date:** 2026-12-21
**Affected documents:**
- `manuscript/MANUSCRIPT_DRAFT_v0.1.md` (EN) + `manuscript/MANUSCRIPT_DRAFT_v0.1_BLIND.md` (blind submission)
- `canon/de/MANUSKRIPT_DRAFT_v0.1.md` (DE version)
- `canon/en/CORRIGENDUM_2026-12-21_DEFORESTATION_D16.md` (its totals are superseded by this document; its lever values remain valid)

> The submitted manuscript body stays a frozen snapshot. Authoritative values: [`canon/STATUS.md`](../STATUS.md) and `canon/data/*.yaml`. Decision record: [`DEC_2026-12-21_c11_strom_deckel`](../decisions/DEC_2026-12-21_c11_strom_deckel.md).

## 1. What changed

| Item | Before | Now | Reason |
|---|---:|---:|---|
| C11 renewable integration | −15.0 | **−11.04** | No derivation since January 2026, and larger than the entire power sector (about 13.8 Gt CO₂ in 2024, IEA Electricity 2025). Now 80% (band 4: renewables 20% → 80%) × 13.8 Gt. |
| Domain C total (absorber C11) | −12.3 | **−11.04** | C12–C14 remain absorbed by C11 (overlap 5.1). |
| D15 + D16 | | unchanged | Checked against IPCC AR6 SPM C.9.1 (agriculture 1.8–4.1 Gt/yr). The group already counts 3.762 net since the D16 derivation. |

## 2. Effect on the headline statements

| Item | Before | **Current** |
|---|---:|---:|
| CO₂ potential, layer 1 = total CO₂ potential | −30.88 (53.5%) | **−29.62 (51.3%)** |
| Net CO₂, scenario B | −16.7 [−21.2, −12.6] (28.9%) | **−15.9 [−20.2, −11.9] (27.5%)** |
| Net CO₂, 50% implementation stress test | −2.92 [−5.9, −0.3] (5.1%) | **−2.49 [−5.3, +0.1] (4.3%)** |
| All greenhouse gases, gross | −44.73 | **−43.47** |
| All greenhouse gases, net, scenario B | −27.2 [−32.0, −22.8] (47.2%) | **−26.4 [−31.1, −22.2] (45.8%)** |

All values in Gt CO₂(eq)/yr; percentages relative to 57.7 Gt CO₂eq (2024). SEC-J scores are unchanged. All totals remain *screened potentials under stated assumptions*, **not forecasts**. The 90% interval of the stress test now reaches slightly above zero.

## 3. Known remaining issues

- Treating the 80% renewable share as the avoided share of power CO₂ is a simplification; cutting the fossil share from 80% to 20% removes about 75% (≈ 10.35 Gt), before demand growth. **Resolved 2026-12-23:** the 80% fossil starting point was wrong. In 2024 the mix was 59.1% fossil and 9.0% nuclear (Ember 2025), so 80% renewables with constant nuclear removes about 81% (≈ 11.2 Gt). The value −11.04 stands ([decision](../decisions/DEC_2026-12-23_c11_herleitung.md)).
- C12–C14 still have no derivation.
- The IEA figure was read from the web page, not yet from the report PDF.
