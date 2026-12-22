# Corrigendum: five levers added after evidence review (canon version update 2026-12-22)

**Date:** 2026-12-22
**Affected documents:**
- `manuscript/MANUSCRIPT_DRAFT_v0.1.md` (EN) + `manuscript/MANUSCRIPT_DRAFT_v0.1_BLIND.md` (blind submission)
- `canon/de/MANUSKRIPT_DRAFT_v0.1.md` (DE version)
- `canon/en/CORRIGENDUM_2026-12-21_PEATLAND_D21.md` (its totals are superseded by this document; its lever values remain valid)

> The submitted manuscript body stays a frozen snapshot. Authoritative values: [`canon/STATUS.md`](../STATUS.md) and `canon/data/*.yaml`. Decision record: [`DEC_2026-12-22_belegte_hebel_aufnahme`](../decisions/DEC_2026-12-22_belegte_hebel_aufnahme.md).

## 1. What changed

29 entries were lost in the 2026 canon transition. They were reviewed against published sources. Those with a global figure for the measure itself, a cost below USD 100/t and a resolved overlap were added.

| Item | Before | Now | Source |
|---|---:|---:|---|
| C15 building operation (new) | – | **−0.70** | IPCC AR6 WGIII, Table 12.4: direct emissions only, range 0.5–1.0. The electricity share (1.3) is covered by C11 and not counted. |
| I39 shift to public transport and cycling (new) | – | **−0.70** | IPCC AR6 WGIII, Table 12.3: public transport 0.5 + bikes and e-bikes 0.2, ±50%. |
| D14 agroforestry (new) | – | **−0.439** | Griscom et al. 2017, SI Table S4, trees in croplands, cost-effective. |
| I40 truck and bus fuel efficiency (new) | – | **−0.40** | IPCC AR6 WGIII, Table 12.3, ±50%. |
| D22 dietary shift (new) | – | **0.0** | IPCC gives 1.7 (1.0–2.7) Gt CO₂e from avoided agricultural production. This is already in the methane layer, so nothing is added to the CO₂ layer. |

All source values refer to 2030.

**Levers under review.** Eight further entries lack sufficient evidence. They are listed in `canon/data/zu_pruefen.yaml` with a transparent estimate, together −0.5 to −1.8 Gt CO₂e/yr. This estimate is shown separately and is **never part of any total**.

## 2. Effect on the headline statements

| Item | Before | **Current** |
|---|---:|---:|
| CO₂ potential, layer 1 = total CO₂ potential | −30.30 (52.5%) | **−32.54 (56.4%)** |
| Net CO₂, scenario B | −16.3 [−20.7, −12.3] (28.3%) | **−17.7 [−22.5, −13.4] (30.7%)** |
| Net CO₂, 50% implementation stress test | −2.72 (4.7%) | **−3.50 (6.1%)** |
| All greenhouse gases, gross | −44.15 | **−46.39** |
| All greenhouse gases, net, scenario B | −26.9 [−31.6, −22.5] (46.6%) | **−28.3 [−33.3, −23.7] (49.0%)** |
| Levers in the canon | 51 | **56** |

All values in Gt CO₂(eq)/yr; percentages relative to 57.7 Gt CO₂eq (2024). SEC-J scores are unchanged; the five new levers have not been scored. All totals remain *screened potentials under stated assumptions*, **not forecasts**.

## 3. Known remaining issues

- The IPCC notes that "potentials within and across sectors cannot be summed" (Table 12.3). Overlaps were checked pair by pair; a joint model run is missing.
- The IPCC wording was read from the HTML version, not yet checked against the PDF.
- SEC-J and the nature gate have not been applied to the new levers.
- The nitrous oxide layer (−5.77 Gt CO₂eq) is about twice total anthropogenic N₂O emissions (about 2.87 Gt CO₂eq in 2020; Tian et al. 2024, https://doi.org/10.5194/essd-16-2543-2024). This affects all greenhouse gas totals, not the CO₂ total, and is not yet corrected.

See `canon/LIMITATIONS.md` #16.
