# Corrigendum: arithmetic, counts, thresholds and supplement paths in Draft v0.1

**Date:** 2026-12-21
**Affected documents:**
- `manuscript/MANUSCRIPT_DRAFT_v0.1.md` (EN) + `manuscript/MANUSCRIPT_DRAFT_v0.1_BLIND.md` (blind submission)
- `canon/de/MANUSKRIPT_DRAFT_v0.1.md` (DE version)
- `canon/en/00_Executive_Summary_EN.md` (carries the same agentic and business-case figures; not changed here)

> The submitted manuscript body stays a frozen snapshot. Authoritative values: [`canon/STATUS.md`](../STATUS.md) and `canon/data/*.yaml`. Source of this corrigendum: an AI blind review of the consolidated draft v0.2 ([`Gutachten3_Blind_v0.2_2026-12-21`](../../manuscript/peer_reviews/Gutachten3_Blind_v0.2_2026-12-21.md)). That review is an AI self-check, not an independent review. The corrections below are applied in `manuscript/MANUSCRIPT_CONSOLIDATED_v0.2.md`. No CO₂ value and no score changes.

## 1. Statements in v0.1 that do not add up

| Statement in v0.1 | Where | Finding |
|---|---|---|
| "Four enabler measures" for G27–H32 | §5.3 | G27–G29 and H30–H32 are **six** measures. |
| n = 40 applications across domains A–J | Abstract, §4.3, §5.3, §5.5, §6 | Tables 1 and 2 list **35** applications in domains A–J and one community entry (36 rows). v0.1 does not say how the count of 40 was composed. `canon/en/05_Governance_Score_EN.md` gives n = 35 for the same mean. |
| Mean SEC 0.914 (SD 0.028), range 0.88–1.00, 29 of 40 (72%) at or above 0.90 | §5.1 | The figures mix two bases. All 36 rows of Table 1: mean **0.917**, SD 0.028, range 0.88–1.00, **29 of 36** (81%). Without the community row (n = 35): mean 0.914, SD 0.025, range 0.88–0.99, 28 of 35 (80%). |
| Domain A average SEC 0.94 | Table 2 | **0.93** (0.99, 0.94, 0.91, 0.91, 0.90, 0.91 give 0.927). |
| Average SEC improvement +8.7% (range +5.3% to +8.4%) | §5.5, Conclusion | The mean lies above the stated maximum. A01 (SEC 0.99) with +5.3% would also exceed the scale maximum of 1.0. Other repository documents give other ranges: individual values up to +22.2% (`canon/en/00_Executive_Summary_EN.md`), +5.7% to +18.2% by domain (`manuscript/JOURNAL_SUBMISSION_PACKAGE.md`). The per-application values are not in the repository. **Not recomputed.** The agentic figures were already historical ([`CORRIGENDUM_2026-05-30`](CORRIGENDUM_2026-05-30.md)). |
| Business case: €500M investment, €84M annual savings, net ROI +78% over five years, payback 2.4 years | §5.6 | Five years of €84M are €420M against €500M invested. That is a five-year return of −16% and a payback of about 6.0 years. No derivation is in the repository. **Not evidenced.** |
| H30 revenue of about €80B/year "is sufficient to self-finance the full Phase 1 implementation of the remaining 29 applications under the €4.5T/year financing target" | §5.6 | €80B/year is below the €500B/year named for Phase 1 in §5.4 and under 2% of €4.5T/year. The count of 29 belongs to an earlier application set. **Not evidenced.** |

## 2. Interpretation thresholds

§3.1 of v0.1 classifies scores as excellent (≥ 0.90), good (0.80–0.89), acceptable (0.70–0.79) and insufficient (< 0.70). This scheme belonged to the three-axis score. For SEC-J the verdict thresholds of PS-U 2.0 apply (`canon/de/06_framework_extensions_v2.0_SECJ.md` §3):

| SEC-J | Verdict |
|---|---|
| ≥ 0.80 | Viable (TRAGFÄHIG) |
| 0.60–0.79 | Conditionally viable (BEDINGT TRAGFÄHIG) |
| 0.40–0.59 | Deficient (DEFIZITÄR) |
| < 0.40 | Not viable (NICHT TRAGFÄHIG) |

C11, the one lever with a calculable SEC-J (0.69), is conditionally viable. Under the v0.1 scheme it would have counted as insufficient.

Falsification 1 in §3.5 of v0.1 uses SEC ≥ 0.70, the lower bound of the v0.1 scheme. The consolidated draft v0.2 uses SEC-J ≥ 0.60, the lower bound of "conditionally viable". This mapping is a choice made in the draft. It is not a canon decision.

## 3. Supplement paths

The paths in the Supplementary Material section of v0.1 no longer exist.

| Path in v0.1 | Current |
|---|---|
| `10_ENGLISH/04_Band4_Applications_EN.md` | `canon/en/04_Band4_Applications_EN.md`; current canon (German): `canon/de/04_Band4_Anwendungen_v4.2.md` |
| `10_ENGLISH/03_Scientific_Core_EN.md` | `canon/en/03_Scientific_Core_EN.md` |
| `10_ENGLISH/05_Governance_Score_EN.md` | `canon/en/05_Governance_Score_EN.md` |
| `04_CONTENT_LEVERS/community_pipeline.py` | not part of this repository; community integrations: `canon/de/04_Band4_Community_Integrations.md` |

## 4. Domain roles

§4.2 of v0.1 calls domains A, G and H enabling and counts E and F among the domains with direct CO₂ impact. Since `co2_master.yaml` v1.11 the domains A and E to H are indirect: their values are shown but not summed ([`CORRIGENDUM_2026-12-20_INDIRECT_DOMAINS`](CORRIGENDUM_2026-12-20_INDIRECT_DOMAINS.md)).

## 5. Known remaining issues

- The methodological findings of the review are open. Among them: the score sums up criteria that the text defines as necessary conditions; all ratings come from one rater; the manuscript describes neither the Monte-Carlo simulation nor the rule by which overlaps are deducted; the CO₂ potential is compared with a CO₂eq baseline; individual justice scores exist for 23 of the 49 levers. See the review file and `canon/LIMITATIONS.md` #20.
- `canon/en/00_Executive_Summary_EN.md` still shows the agentic and business-case figures of section 1.
