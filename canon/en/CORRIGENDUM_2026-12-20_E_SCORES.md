# Corrigendum: S, E and C scores, score averages and just-transition requirement

**Date:** 2026-12-20
**Affected documents:**
- `manuscript/MANUSCRIPT_DRAFT_v0.1.md` (EN) + `manuscript/MANUSCRIPT_DRAFT_v0.1_BLIND.md` (blind submission)
- `canon/de/MANUSKRIPT_DRAFT_v0.1.md` (DE version)
- `manuscript/COVER_LETTER_EarthSystemGovernance.md`
- `canon/en/CORRIGENDUM_2026-05-30.md` (its SEC-J mean of 0.90 is superseded by this document)

> The submitted manuscript body stays a frozen snapshot. Authoritative values: [`canon/STATUS.md`](../STATUS.md) and `canon/data/*.yaml`. Decision records: [`DEC_2026-12-19_E_methode`](../decisions/DEC_2026-12-19_E_methode.md) [`DEC_2026-12-20_s_c_belege_pruefung`](../decisions/DEC_2026-12-20_s_c_belege_pruefung.md) and [`DEC_2026-12-18_just_transition_querschnitt`](../decisions/DEC_2026-12-18_just_transition_querschnitt.md). CO₂ values: see [`CORRIGENDUM_2026-12-20`](CORRIGENDUM_2026-12-20.md).

## 1. S, E and C are graded expert judgements and need evidence

§3.1 of v0.1 defines `E(M) = 1 − R(M) / R_max`. The efficiency scores in the repository were never calculated with this or any other cost formula, and none of them had a source. Since 2026-12-19:

- E is a graded expert judgement on five anchors (0.00 / 0.25 / 0.50 / 0.75 / 1.00), relative to realistic alternatives for the same goal.
- E is assigned only with evidence. Otherwise it is `?`, meaning *not evidenced*. This is not a finding of inefficiency.
- Without E, the SEC-J score of a lever is not calculable. An average lapses as soon as one lever of the group lacks E.

Since 2026-12-20 the same rule applies to S and C:

- S needs an evidenced size of the problem and an evidenced contribution of the lever. The formula `S(M) = W(M) / W_min` in v0.1 was never backed by a derived `W_min`.
- C is set by the most severe documented conflict. 0.75 and 1.00 need a source that covers the whole lever.
- S is evidenced for 5, E for 5 and C for 12 of the 43 rated levers. SEC-J needs all three.

## 2. Effect on the scores

v0.1 uses the earlier three-axis SEC score. The comparison below therefore also shows the last SEC-J value before this change.

| Lever | SEC-J before | S now | E now | C now | **SEC-J now** |
|---|---:|---:|---:|---:|---:|
| C11 Renewable energy | 0.93 | 0.75 | 0.75 | 0.50 | **0.69** |
| D16 Soil carbon sinks | 0.90 | ? | 0.75 | 0.50 | **not calculable** |
| K01 Mangroves | 0.93 | ? | 0.50 | 0.50 | **not calculable** |
| K02 Seagrass | 0.92 | ? | 0.00 | ? | **not calculable** |
| K04 Salt marshes | 0.90 | ? | 0.00 | 0.50 | **not calculable** |
| 38 further levers | various | mostly ? | ? | mostly ? | **not calculable** |

K02 and K04 carry E = 0.00 with respect to the cost per tonne of CO₂ only; coastal protection and fisheries are not included. Domain K is not part of v0.1.

| Statement in v0.1 | Where | **Current** |
|---|---|---|
| Average SEC score 0.914 (SD 0.028, range 0.88–1.00) | Abstract, §5.1, Conclusion | **not calculable** |
| 29 of 40 applications "Excellent" (≥ 0.90) | §5.1 | **withdrawn**, no current counterpart |
| SEC score per application and domain averages | Tables 1 and 2 | **not calculable**, except C11 |
| SEC scores 0.91 and 0.93 for domains I and J | §6.4, item 1 | **not calculable** |
| `E(M) = 1 − R(M) / R_max` | §3.1 | **replaced** by the graded judgement with evidence |

J, the justice veto (none triggered) and the justice warnings (B09, B11, B12) are unchanged.

## 3. Just-transition requirement

v0.1 addresses burden distribution through lever E21 (§6.3). Since 2026-12-18 a requirement applies to **every lever whose implementation reduces jobs in a sector**, regardless of its justice score:

1. retraining with income security during the whole transition,
2. replacement jobs or site commitments in the same region,
3. participation of the workforce and other affected people in planning,
4. reintegration into work as the goal, monitored through the re-employment rate.

Sectors named: steel, cement/concrete/construction, automotive, chemicals, fossil energy, ports and shipping, and arms (workers affected by conversion). The requirement does not change any score.

## 4. Known remaining issues

- All S, E and C values are the author's judgement prepared with AI support. They have not been reviewed independently.
- The five community integrations were listed with S = E = C = 1.0. None of these values is evidenced; they are now `?`. F22, G28 and G29 never had values.
- Several CO₂ values are under review, among them D17, J01, C-2026-008 and the indirect effects of domains A and E to H. They are unchanged here.

See `canon/LIMITATIONS.md` #19.
