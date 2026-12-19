# Corrigendum: CO₂ values of D19 and K03 (canon version update 2026-12-19)

**Date:** 2026-12-19
**Affected documents:**
- `manuscript/MANUSCRIPT_DRAFT_v0.1.md` (EN) + `manuscript/MANUSCRIPT_DRAFT_v0.1_BLIND.md` (blind submission)
- `canon/de/MANUSKRIPT_DRAFT_v0.1.md` (DE version)
- `manuscript/COVER_LETTER_EarthSystemGovernance.md`
- `canon/en/CORRIGENDUM_2026-10-14.md` and `canon/en/CORRIGENDUM_2026-12-12.md` (their current values and percentages are superseded by this document)

> The submitted manuscript body stays a frozen snapshot. Authoritative values: [`canon/STATUS.md`](../STATUS.md) and `canon/data/*.yaml`. Decision record: [`DEC_2026-12-19_d19_k03_flaechenrechnung`](../decisions/DEC_2026-12-19_d19_k03_flaechenrechnung.md).

## 1. What changed

Two lever values had no derivation and did not match the area and yield stated in Volume 4:

| Lever | Volume 4 assumptions | Previous | **Corrected** |
|---|---|---:|---:|
| D19 Algae biorefinery | 5,000 ha × 30 t/ha/yr × 1.8 t CO₂/t | −0.3 Gt | **−0.0003 Gt** |
| K03 Kelp restoration | 5–8 million ha × 1–2 t CO₂/ha/yr | −0.20 Gt | **−0.01 Gt** (−0.005 to −0.016) |

## 2. Effect on the headline statements

| Item | Previous | **Current** |
|---|---:|---:|
| CO₂ potential, Layer 1 | −57.05 (98.9%) | **−56.56 (98.0%)** |
| Total CO₂ potential (hard + avoided) | −85.55 (148.3%) | **−85.06 (147.4%)** |
| Net CO₂, Scenario B | −42.2 [−51.6, −33.8] (73.1%) | **−41.9 [−51.2, −33.5] (72.6%)** |
| Net CO₂, 50% implementation stress test | −14.3 (24.8%) | **−14.2 (24.5%)** |
| All greenhouse gases, gross | −68.90 | **−68.41** |
| All greenhouse gases, net, Scenario B | −51.2 (88.7%) | **−50.9 (88.2%)** |

All values in Gt CO₂(eq)/yr; percentages relative to 57.7 Gt CO₂eq (2024). Lever count, domains and SEC-J scores are unchanged. All totals remain *screened potentials under stated assumptions*, **not forecasts**.

## 3. Known remaining issues

The protein and biodiesel quantities listed for D19 do not match 5,000 ha either. K01, K02 and K04 lack a per-lever derivation; their sum is within the range reported in the literature. See `canon/LIMITATIONS.md` #18.
