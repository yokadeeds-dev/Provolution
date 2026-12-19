# Corrigendum: CO₂ values of K01, K02 and K04 (canon version update 2026-12-20)

**Date:** 2026-12-20
**Affected documents:**
- `manuscript/MANUSCRIPT_DRAFT_v0.1.md` (EN) + `manuscript/MANUSCRIPT_DRAFT_v0.1_BLIND.md` (blind submission)
- `canon/de/MANUSKRIPT_DRAFT_v0.1.md` (DE version)
- `manuscript/COVER_LETTER_EarthSystemGovernance.md`
- `canon/en/CORRIGENDUM_2026-12-19.md` and earlier corrigenda (their current totals and percentages are superseded by this document; the D19 and K03 values remain valid)

> The submitted manuscript body stays a frozen snapshot. Authoritative values: [`canon/STATUS.md`](../STATUS.md) and `canon/data/*.yaml`. Decision record: [`DEC_2026-12-20_k01_k02_k04_herleitung`](../decisions/DEC_2026-12-20_k01_k02_k04_herleitung.md).

## 1. What changed

Three lever values were midpoints of a placeholder range without a calculation. They are now derived as protection plus restoration, with rates from Griscom et al. 2017 (SI Appendix, https://doi.org/10.1073/pnas.1710465114):

| Lever | Protection | Restoration | Previous | **Derived** (range) |
|---|---|---|---:|---:|
| K01 Mangroves | 130 Mt CO₂/yr | 8.5 million ha × 55.7 t CO₂/ha/yr | −0.75 Gt | **−0.60 Gt** (−0.36 to −0.88) |
| K02 Seagrass | 132 Mt CO₂/yr | 10 million ha × 12.5 t CO₂/ha/yr | −0.35 Gt | **−0.26 Gt** (−0.10 to −0.41) |
| K04 Salt marshes | 42 Mt CO₂/yr | 36 Mt CO₂/yr on 2 million ha | −0.20 Gt | **−0.08 Gt** (−0.02 to −0.16) |

## 2. Effect on the headline statements

| Item | 2026-12-19 | **Current** |
|---|---:|---:|
| CO₂ potential, Layer 1 | −56.56 (98.0%) | **−56.20 (97.4%)** |
| Total CO₂ potential (hard + avoided) | −85.06 (147.4%) | **−84.70 (146.8%)** |
| Net CO₂, Scenario B | −41.9 [−51.2, −33.5] (72.6%) | **−41.6 [−51.0, −33.4] (72.2%)** |
| Net CO₂, 50% implementation stress test | −14.2 (24.5%) | **−14.0 (24.3%)** |
| All greenhouse gases, gross | −68.41 | **−68.05** |
| All greenhouse gases, net, Scenario B | −50.9 (88.2%) | **−50.7 (87.8%)** |

All values in Gt CO₂(eq)/yr; percentages relative to 57.7 Gt CO₂eq (2024). Lever count, domains and SEC-J scores are unchanged. All totals remain *screened potentials under stated assumptions*, **not forecasts**.

## 3. Known remaining issues

- The derivation rests on one source. Macreadie et al. 2021 report the same totals as Griscom et al. 2017 and are therefore not an independent confirmation.
- 58% of the restoration effect is avoided decay of old soil carbon, which assumes that degraded areas still hold half of their stock and ends after about 20 years. Without it, the three levers would sum to about 0.57 instead of 0.94 Gt.
- The mangrove protection value assumes a loss rate of 0.7% per year; recent area data show a net loss of about 0.14% per year.

See `canon/LIMITATIONS.md` #18.
