# An evidence rule for scoring climate mitigation measures with a justice veto

**Tobias Dietz**
Independent Researcher, Hamm (Westfalen), Germany · ORCID 0009-0006-2349-9002 · yokadeeds-dev@provolution.org

> **Manuscript draft v2, 2026-12-30. Not submitted, not peer reviewed.** Target: *npj Climate Action*, Article. Protocol paper without CO₂ figures and without a ranking (scope decided by the author on 2026-12-21). Values follow `canon/data/impact_master.yaml`; all derived numbers are recomputed by `studies/PAPER_A_SCALE_2026-12-30/scale_properties.py`. Text in **[square brackets]** must be settled before submission. The German reading version, `PAPER_A_DE.md`, lists the open points and a checklist of the values to verify.

## Abstract

Scores for screening climate mitigation measures are only as reliable as the judgements behind them. Here we present SEC-J, a screening protocol that rates measures on four axes: sufficient impact (S), efficiency against realistic alternatives (E), consistency with other measures (C) and justice (J). Fixed, disclosed weights combine the axes, and J below 0.50 vetoes a measure. A value is assigned on an anchored five-step scale only where a cited source supports it; otherwise no score is calculated. Applied to 43 previously rated climate levers, this rule leaves S evidenced for five, E for five and C for twelve levers, and J for eleven of 25. One lever can be scored. All 33 evidenced values are lower than the values they replace. They are AI-assisted author judgements without independent confirmation. We therefore specify, before collecting data, a rater test that can fail.

## Introduction

Climate mitigation requires choosing among many measures that differ in effect, cost and side effects. Climate policy strategies have been evaluated with a variety of climate–economy or integrated assessment models, whose complexity, many driving assumptions and limited inclusion of stakeholders raise the question of how far they can inform policy makers [1]. Integrated assessment models have also been criticised because their results depend on input assumptions that are largely arbitrary [2]. Decision-making under deep uncertainty offers methods that explore the space of scenarios systematically [3], and the wedge approach introduced the portfolio logic of combining many measures of comparable size [4]. These approaches answer different questions from a transparent first screening of individual measures, which is the use we address here.

Multi-criteria decision analysis (MCDA) is widely used in climate policy to weigh economic, environmental, social and political objectives that models handle poorly [5, 6]. A critical review of 73 such studies found that pairwise-comparison methods such as AHP are most often used to set criteria weights and that a little less than half of the studies report a sensitivity analysis [1]. Non-compensatory aggregation, in which a weakness on one criterion cannot be offset by strengths on others, is well established in the MCDA literature [7], comparisons of methods for sustainability assessment distinguish compensatory from non-compensatory approaches [8], and outranking methods of the ELECTRE family use veto thresholds [9]. We therefore claim novelty neither for multi-criteria scoring in climate policy nor for a veto rule. Justice has been proposed as part of feasibility assessments of climate mitigation, in a conceptual framework that combines feasibility with recognitional, procedural and distributional justice but provides no scoring procedure [10]. Interactions between measures have been mapped for climate action and the Sustainable Development Goals [11] and screened as policy coherence [12].

A score is only as informative as the judgements that enter it. Our own earlier work illustrates the risk. A previous version of the framework presented here assigned axis values to most levers of its catalogue and reported means and a ranking. A later source audit found that none of the earlier S and C values was fully supported by a cited source, and that most of the earlier E values were not supported either. We withdrew those values, together with the means and the ranking built on them. This paper starts from that correction.

Here we present SEC-J as a screening protocol for climate measures. S asks whether the impact of a measure is sufficient relative to the size of the problem it addresses, E rates its resource use against realistic alternatives for the same goal, C rates the most severe documented conflict with other measures, and J rates the distribution of burdens and benefits, especially for disadvantaged groups. The labels S, E and C are not the sustainability strategies of sufficiency, efficiency and consistency, which describe how a measure reduces demand or impact [13]; a measure can score high on S whichever strategy it follows. The axes are combined in a weighted sum with fixed weights that we state as normative choices. This sum is compensatory. The only non-compensatory element is the justice veto. The protocol adds one rule that we regard as its core: a value is assigned only where a cited source supports it. Otherwise the axis is marked as not evidenced, no score is calculated, and nothing is imputed or averaged. In health care, the GRADE approach rates the quality of evidence separately from the strength of a recommendation [14]; our rule is simpler and stricter, because missing evidence blocks the score instead of lowering a confidence grade.

We report how far the evidence carries the protocol when this rule is applied to 43 previously rated climate levers, how the only computable score reacts to changes in values and weights, and what the scale can and cannot separate by construction. We then specify a test with independent raters whose decision rule is fixed before any data are collected. The paper reports neither a ranking of measures nor emission potentials.

## Results

### Evidence status by axis

Of the 43 rated levers, S is evidenced for five, E for five and C for twelve. Of the 25 levers that carried an individual J value, J is evidenced for eleven (Table 2). These are 33 evidenced values in total. One lever, the integration of renewable electricity (C11), is evidenced on all four axes. Three levers are evidenced on three axes, four on two, twelve on one and 23 on none. Four of the eleven catalogue domains (A, E, F and G) contain no evidenced value on any axis.

Two of the 43 levers, I35 and I36, are candidates from outside the catalogue. Without them, S is evidenced for four of 41 levers, E for five, C for twelve, and J for ten of 23.

Most evidenced values sit in the middle of the scale. Eleven of the twelve C values are 0.50, meaning relevant but solvable conflicts, and one is 0.25. Ten of the eleven J values are 0.50, meaning mixed effects on disadvantaged groups, and one is 0.75. No evidenced J value lies below the veto threshold. For the other 14 levers the veto is recorded as not checked: these levers are neither excluded nor cleared.

Not all evidenced values are equally well supported. We retain two of them but mark them with † as weakly evidenced and worth pursuing. The S value of H32 now rests on a ratio: if all national pledges under the Paris Agreement were fully implemented, emissions in 2035 would be 12–15% below 2019, whereas 35% is needed for 2 °C and 55% for 1.5 °C [15]. This is about one-fifth to just over two-fifths of the need. It is an upper bound, because the pledges are not yet implemented and the share attributable to coordination is not isolated. For the Kyoto Protocol, one study found no significant lasting reduction [16]. We therefore assign the lower step and keep the mark. The S value of I35 was lowered from 0.50 to 0.25 on 1 January 2027. The former value measured fewer accidents, not the climate effect. Modelled fuel savings are only 1–8%, depending on road type [17], whereas a 35% cut in emissions is needed for 2 °C. Even 0.25 is an upper limit: in a British field trial the CO₂ effect ranged from −5.8% to +2.8%, depending on speed limit and calculation method [18]. The road safety benefit is large but is not counted here. The mark on the C value of H30 was removed, because its main source has now been read in the original and a further study shows that the distributional conflict is serious but solvable [19, 20]. Without the two marked values, 31 would remain: S for three levers, E for five, C for twelve and J for eleven. The score of C11 depends on none of them. In addition, three J values (C11, C12 and I35) were recorded as close calls. For C12, reading the documented burden of cobalt mining as not avertable would give 0.25 and trigger the veto.

### The one computable score

For C11 the evidenced values are S = 0.75, E = 0.75, C = 0.50 and J = 0.50. The score is SEC-J = 0.6375, reported as 0.64, which the protocol classes as conditionally viable. The class is fragile. Lowering any one of S, E or C by a single step moves C11 into the class "deficient" (0.56 to 0.58), and lowering J by one step triggers the veto. Raising any single axis by one step leaves the class unchanged (0.68 to 0.71). Equal weights give 0.625. The justice-weighted variant of the protocol gives 0.600, exactly on the class boundary. With these four values the score can only lie between 0.50 and 0.75, whatever the weights, and it reaches 0.60 only if S and E together carry at least 40% of the weight.

### Evidenced values against earlier values

Each of the 33 evidenced values is lower than the value it replaces. The median change is −0.42 on the 0–1 scale, and by axis −0.65 for S (n = 5), −0.40 for E (n = 5), −0.42 for C (n = 12) and −0.38 for J (n = 11). The smallest change is −0.07 and the largest −0.88. The audit classed the 43 earlier S values as fully supported in no case, partly supported in 23, without evidence in six and contradicted in 14. For C the counts were 0, 16, 15 and 12. For E, 33 of the 35 values checked had no source that carried them.

These differences do not measure the quality of the levers. They measure how far unsourced judgement had drifted from what the cited literature supports under the present rule. Part of the shift is a consequence of the rule itself, because C follows the most severe conflict and values above 0.50 on C and J require positive evidence.

### What the scale can and cannot separate

Five steps on four axes give 625 combinations, of which 375 pass the veto. Of these, 28 are viable, 114 conditionally viable, 152 deficient and 81 not viable. Three properties follow by construction.

First, a zero on one axis can be offset. A measure with S = 0, that is, with no appreciable effect on the problem, can still reach 0.70, and six of the 75 combinations with S = 0 that pass the veto reach the class "conditionally viable". For C = 0 the figures are the same; for E = 0 the maximum is 0.75, with twelve of 75 combinations. The flag for values below 0.40 makes such cases visible but does not exclude them.

Second, a measure with C = 0.50 and J = 0.50 cannot exceed 0.775 and so cannot be classed as viable. In the current evidence, every lever for which both axes are evidenced has exactly these two values.

Third, the warning threshold for J, 0.80, lies above the anchor 0.75. On the five-step scale only J = 1.00 avoids the warning, so all eleven evidenced J values carry it. In this form the warning does not discriminate.

### Levers added later

The audit describes the levers rated up to 21 December 2026. Between 20 and 27 December, twelve further levers were added to the catalogue. An AI-generated first assessment assigned J for eight of them under the same rule and left four as not evidenced; S, E and C have not been assessed. **[On 30 December 2026 the author rated J for six of the twelve levers on a form without the AI values. The comparison is pending and must be added or omitted consistently before submission.]** These values are not part of the 33 values reported here, and no lever added later has a score.

### A specified test with independent raters

No independent person has yet applied the scale. We therefore specify a test before collecting data (Methods, Table 3). At least three, and if possible five, external raters score 16 blinded case descriptions: twelve levers from the catalogue and four options that the catalogue rejected or deferred (biofuels for vehicle propulsion, new nuclear power, bioenergy with carbon capture together with direct air capture, and solar geoengineering). The test passes only if the raters agree with each other, separate the comparison cases from the levers and leave few totals missing. The author's values do not enter the decision.

We probed the decision rule with five simulated raters (Table 4). Uniform ratings and random ratings fail in every run. Raters who agree with each other on randomly permuted cases still pass in 4% of runs and pass coarsely in 1%. Raters who reproduce broadly spread values with small noise (0.05) always pass, and with larger noise (0.10) they pass in 79% of runs and coarsely in the rest. If raters reproduced the author's former, narrowly clustered values, the result would almost always be a coarse pass: the scale would separate strong from weak cases, but not the levers from each other.

## Discussion

Applying a simple evidence rule to our own framework removed almost all of its scores. That is the main result of this paper, and it concerns the method more than the levers. A catalogue that had been published with axis values, means and a ranking turned out to support one score. We see two readings. The negative one is that SEC-J cannot currently screen a catalogue of this kind. The constructive one is that the protocol now shows where it is silent, which axis is missing, and which source would change that. Both hold.

The rule has a cost. Most levers receive no score, and a user who needs a decision today gets little help. Imputation, expert elicitation without sources or averages over domains would fill the gaps, and our earlier version did so. We think a visible gap is preferable to a number whose origin cannot be traced, but this is a methodological choice and not a finding. The mark "not evidenced" says that our search found no source that satisfies the rule. It does not say that a measure is ineffective, inefficient or unjust.

The justice veto shows this most clearly. A veto needs evidence of clear harm that cannot be averted by design, and that evidence must concern the measure as a whole. For 14 of 25 levers we found no source that meets the rule on either side. A protocol that reported "no veto triggered" without this number would suggest a clearance that was never carried out. The demand cuts both ways: groups whose burdens are poorly studied are less likely to trigger a veto. An evidence rule therefore inherits the blind spots of the literature, and participation of affected groups cannot be replaced by it.

Compared with established approaches, SEC-J is modest. Its weighted sum is an ordinary compensatory aggregation, and its veto is related to the veto thresholds of outranking methods [9], although it acts on one criterion of a single measure and not on pairwise comparisons. It provides a scoring procedure where the feasibility and justice framework of Sevekari et al. [10] deliberately stays conceptual, but it reduces recognitional, procedural and distributional justice to one number, which loses information. It does not model interactions between measures, as SDG mappings do [11], and records only the most severe conflict.

The construction has weaknesses that the evidence rule does not cure. The anchors are ordered categories, yet the weighted sum treats the distance between neighbouring steps as equal; we have no evidence for this. The weights are normative and were not elicited from anyone. Because the sum is compensatory, a measure without appreciable effect can still be classed as conditionally viable. A minimum value on S would close this gap, but introducing one now, after seeing the values, would be an adjustment to the result; we leave it to a later version that is fixed before new values are assigned. The same applies to the warning threshold for J, which was set for finely graded values and no longer discriminates on the five-step scale. Taking the most severe conflict for C, and asking for positive evidence above 0.50 for C and J, pushes values down. Thresholds that were chosen for the earlier, higher values may therefore be too strict for evidenced ones.

The evidence base is also limited. The search was rapid and not a systematic review, and most sources for J were read as abstracts only. A single source can carry a value, so a different search could lead to different values. The sources measure costs, conflicts or distributional effects; none of them measures S, E, C or J directly, and the step from finding to anchor remains a judgement. That step was proposed by a large language model and adopted by the author, who also developed the framework. We regard this as the most important reservation about the 33 values. The catalogue itself grew historically and was not derived from a closed scheme, so the shares reported here describe this catalogue and cannot be generalised to climate measures at large.

The planned test addresses only part of this. It examines whether independent people can use the scale consistently and whether they separate options that the catalogue accepted from options it did not. It examines neither the evidence rule nor the author's values, and a pass would not confirm them. Its case descriptions are not equally sourced: those of the levers derive from our own framework and contain statements without sources, whereas those of the comparison cases were newly written with sources and describe drawbacks more openly. Part of any separation may stem from this difference. The rubric tells raters that values below 0.50 trigger a veto, which may discourage such values. If raters score the comparison cases as high as the levers, that would be a finding about the selection of our catalogue, and we will report it as such.

What would make SEC-J useful is therefore clear: full-text verification of the evidenced values, a second human rating of J, evidence searches directed at the missing axes, and the rater test. Until then, SEC-J should be read as a way to document what is known about a measure and what is not, and not as a basis for choosing between measures.

## Methods

### Levers and audit set

The framework's catalogue comprised 44 climate levers in eleven domains (A to K) at the time of the audit, plus five community entries without values. A lever is a technical, organisational or political measure with a described effect on emissions or on the conditions for reducing them. The set grew over several iterations and was consolidated in May 2026. It was not derived deductively, and its inclusion and exclusion decisions are documented value and method decisions. The audit covered every lever that carried axis values: 41 of the 44 catalogue levers (F22, G28 and G29 had never been rated) and the two candidates I35 and I36, together 43. Of these, 25 carried an individual J value; the others had carried only domain means for J, which are not used here. The reference state is version 2.45 of the data file `impact_master.yaml` of 1 January 2027. It differs from the state after the audit (version 2.21 of 21 December 2026) in one of the 33 evidenced values: S of I35 was lowered from 0.50 to 0.25 (see Results).

### Axes and anchors

Each axis has five anchors: 0, 0.25, 0.50, 0.75 and 1 (Table 1). J considers four aspects: conflicts of interest (J1), participation of those affected (J2), distribution of costs and benefits (J3), and protection or burdening of vulnerable groups (J4). In evidence-based scoring only the five anchor values are assigned, to avoid false precision. In the rater test the same anchors are used, but raters may choose values in steps of 0.05.

### Evidence rule

A value counts only if a cited source supports it. Otherwise the axis is marked "?" (not evidenced). Earlier values were never used as a starting point. Means over domains or over the catalogue are not formed.

*S.* A value requires that the size of the problem and the contribution of the measure are both evidenced, so that a ratio can be formed; that the source concerns the main part of the measure; that the number was read in the source itself; and that there is no equally strong opposing source and the range does not extend over more than two adjacent steps. The value is the step closest to the ratio. The value 1.00 is given only if the goal is fully reached.

*E.* A value requires that the source compares cost or effort with at least one realistic alternative for the same goal, or allows such a comparison; that it covers the main part of the measure; that the number was read in the source itself; and that there is no equally strong opposing source.

*C.* The value follows the most severe documented conflict of a main component of the measure. The source must show how severe the conflict is and whether it can be solved. The values 0.75 and 1.00 require a source that covers the whole measure; finding no conflict is not sufficient.

*J.* A value requires a source that describes the distributional effect of a main component on disadvantaged groups. The value 0.50 is given for mixed effects or for a serious burden that the source describes as avertable by design, participation or regulation. The values 0.25 and 0, which trigger the veto, require a source that concerns the measure as a whole and shows a clear worsening that is not avertable. The values 0.75 and 1.00 require evidence of an improvement for disadvantaged groups, and 1.00 additionally their participation.

*Mark for weak evidence (†).* A value is marked as weakly evidenced and worth pursuing if its source meets the rule only in part but the author considers the lever worth a further search for evidence. The mark was introduced on 30 December 2026, after the evidence audit, and reviewed on 1 January 2027 after a targeted search, when it was removed from C of H30. It changes neither the value nor any calculation, and it is not a judgement on the quality of the lever. It applies to two values: S of H32, whose ratio is an upper bound that does not isolate the contribution of coordination (needed: a study that separates the effect of coordination from national action); and S of I35, which is an upper limit because the sign of the CO₂ effect varies between road types (needed: a network-wide estimate of the emission effect).

### Aggregation, veto and classes

If all four axes are evidenced and J ≥ 0.50, the score is

SEC-J = 0.30·S + 0.25·E + 0.30·C + 0.15·J.

If J < 0.50, the measure is excluded and no score is reported. If any axis is "?", no score is calculated. If J is "?", the veto is recorded as not checked. Scores of at least 0.80 are classed as viable, from 0.60 to below 0.80 as conditionally viable, from 0.40 to below 0.60 as deficient, and below 0.40 as not viable. Values of S, E or C below 0.40 raise a flag that must be reported but does not exclude the measure. J below 0.80 raises a warning. A justice-weighted variant uses 0.25, 0.15, 0.20 and 0.40 for S, E, C and J. Weights, thresholds and classes are normative settings of the author. They were set before the evidence audit and were not changed after it.

### Evidence audit

The audit took place from 18 to 21 December 2026, first for E, then for S and C, then for J. For each lever and axis, sources were searched in OpenAlex and on the web, including publications of international organisations, and compared with the anchors. The reasoning, the source and close calls were recorded for each value in dated decision files in the repository. For J, abstracts were read, with one source read in the open full text; for S, E and C, the depth of reading ranged from abstracts and web pages to full documents. No systematic review protocol was used, and search strings were not fixed in advance. The earlier values were classed as supported, partly supported, without evidence or contradicted by a source.

### Properties of the scale

All combinations of the five anchor values on four axes (5⁴ = 625) were enumerated and classified. For C11, each axis was shifted by one step in both directions, and the score was recomputed with equal weights and with the justice-weighted variant. The bounds under arbitrary non-negative weights that sum to one follow from the smallest and largest axis value. All calculations use exact fractions.

### Design of the rater test

*Cases.* Twelve levers were drawn deterministically (seed 42) from the 20 individually rated levers with a full description in the framework, stratified by domain (B 3, C 2, D 3, I 1, J 1, K 2). The lever with the lowest former J value was set as mandatory. Four comparison cases were taken from the options that the catalogue documents as rejected or deferred. That they are weaker is the assumption of the test. All 16 cases carry neutral codes in random order. Ratings, scores and references to the framework were removed from the descriptions, and an automatic check stops the build if traces remain. Two further cases serve for training only.

*Raters.* At least three raters, with a target of five, from climate policy or governance, energy systems or life-cycle assessment, and social science or climate justice. Raters must not be co-authors, must not have been involved in the project and must not know the author's scores. AI systems do not count as raters. The scores and the roles of the cases are visible in the public repository; raters therefore receive only the test package and no link to the repository. Blinding is thus a matter of agreement and cannot be enforced.

*Procedure.* After an introduction with the training cases, raters score all 16 cases independently. They may mark an axis as "?" and give their confidence and the time needed. Six randomly chosen cases are to be rated again after at least 14 days. The case descriptions currently exist in German only. **[The analysis script does not yet evaluate the repeated ratings; this must be added before registration.]**

*Decision rule.* The test passes if all five criteria in Table 3 are met, and passes coarsely if only the fifth is not met. Agreement is measured with Krippendorff's α [21] for interval data. The lower bound of 0.667 is commonly used for tentative conclusions and 0.80 for reliable data [21]. For the test, SEC-J is computed from the four ratings without applying the veto, because an excluded case would otherwise have no value; the number of ratings with J < 0.50 is reported. Intraclass correlations, the distance and rank correlation to the author's former values, and agreement on the J warning are reported but do not enter the decision.

*Registration.* The protocol, rubric, case descriptions and analysis script will be frozen with a commit identifier and preregistered [22] before any rating is received. **[Not yet registered; platform and identifier to be added.]** Results will be published whatever the outcome.

*Participants.* Raters appear only under pseudonyms. Apart from field and years of experience, which are voluntary, no personal data are collected, and participation requires consent. **[Whether ethical review is required must be clarified before recruitment.]**

### Statistics and reproducibility

The evidence status is a full count of the 43 rated levers; no sample was drawn and no inferential statistics are reported for it. Medians of changes refer to the evidenced values only (n = 33). In the rater test, separation is assessed with an exact one-sided permutation test over all 1,820 ways of choosing four of 16 cases, with a significance level of 0.05. Dispersion is the mean over cases of the standard deviation between raters. The number of raters was set by feasibility; no power analysis was carried out. The decision rule was probed with five simulated raters and 100 runs per scenario (one run for scenarios without randomness). The simulations are illustrative and do not represent human raters. No data from human raters have been collected.

### Use of artificial intelligence

Large language models were used throughout this work. Anthropic's Claude searched for and read sources, proposed the evidence classification and the 33 evidenced axis values with their reasons, wrote the analysis code, checked the consistency of the data files, and drafted and revised this manuscript. Google's Gemini was used for earlier structured self-audits of the method. These audits are self-checks and not independent review. The author decided on the evidence rule and the handling of missing values and adopted the proposed values. **[To be confirmed by the author before submission: "The author checked every evidenced value and every cited source against the original and takes full responsibility for the content." This check has not yet been documented.]**

## Data availability

The lever data, all axis values with sources, the decision files and the test materials are available in the public repository https://github.com/yokadeeds-dev/provolution. **[Archived version with persistent identifier to be added.]**

## Code availability

The scripts for the scale properties (`studies/PAPER_A_SCALE_2026-12-30/`), the case selection, the test analysis and the probe of the decision rule (`studies/SECJ_INDEPENDENT_TEST_2026-10-14/`) are available in the same repository.

## References

1. Doukas, H. & Nikas, A. Decision support models in climate policy. *Eur. J. Oper. Res.* **280**, 1–24 (2020). https://doi.org/10.1016/j.ejor.2019.01.017
2. Pindyck, R. S. Climate change policy: what do the models tell us? *J. Econ. Lit.* **51**, 860–872 (2013). https://doi.org/10.1257/jel.51.3.860
3. Marchau, V. A. W. J., Walker, W. E., Bloemen, P. J. T. M. & Popper, S. W. (eds) *Decision Making under Deep Uncertainty: From Theory to Practice* (Springer, 2019). https://doi.org/10.1007/978-3-030-05252-2
4. Pacala, S. & Socolow, R. Stabilization wedges: solving the climate problem for the next 50 years with current technologies. *Science* **305**, 968–972 (2004). https://doi.org/10.1126/science.1100103
5. Bhardwaj, A., Joshi, M., Khosla, R. & Dubash, N. K. More priorities, more problems? Decision-making with multiple energy, development and climate objectives. *Energy Res. Soc. Sci.* **49**, 143–157 (2019). https://doi.org/10.1016/j.erss.2018.11.003
6. Nikas, A. et al. Multi-criteria decision support in climate policy: a decade-long systematic literature review following the Paris Agreement. *Energy Strategy Rev.* **68**, 102418 (2026). https://doi.org/10.1016/j.esr.2026.102418
7. Munda, G. & Nardo, M. Noncompensatory/nonlinear composite indicators for ranking countries: a defensible setting. *Appl. Econ.* **41**, 1513–1523 (2009). https://doi.org/10.1080/00036840601019364
8. Cinelli, M., Coles, S. R. & Kirwan, K. Analysis of the potentials of multi criteria decision analysis methods to conduct sustainability assessment. *Ecol. Indic.* **46**, 138–148 (2014). https://doi.org/10.1016/j.ecolind.2014.06.011
9. Roy, B. The outranking approach and the foundations of ELECTRE methods. *Theory Decis.* **31**, 49–73 (1991). https://doi.org/10.1007/bf00134132
10. Sevekari, M., Brown, C., Díaz-General, E. & Rounsevell, M. Justice can and should become a part of feasibility assessments for climate mitigation policies. *npj Clim. Action* **4**, 48 (2025). https://doi.org/10.1038/s44168-025-00255-0
11. Fuso Nerini, F. et al. Connecting climate action with other Sustainable Development Goals. *Nat. Sustain.* **2**, 674–680 (2019). https://doi.org/10.1038/s41893-019-0334-y
12. Nilsson, M. et al. Understanding policy coherence: analytical framework and examples of sector–environment policy interactions in the EU. *Environ. Policy Gov.* **22**, 395–423 (2012). https://doi.org/10.1002/eet.1589
13. Zell-Ziegler, C. et al. Enough? The role of sufficiency in European energy and climate plans. *Energy Policy* **157**, 112483 (2021). https://doi.org/10.1016/j.enpol.2021.112483
14. Guyatt, G. H. et al. GRADE: an emerging consensus on rating quality of evidence and strength of recommendations. *BMJ* **336**, 924–926 (2008). https://doi.org/10.1136/bmj.39489.470347.ad
15. United Nations Environment Programme. *Emissions Gap Report 2025: Off Target* (UNEP, 2025). https://www.unep.org/resources/emissions-gap-report-2025
16. Almer, C. & Winkler, R. Analyzing the effectiveness of international environmental policies: the case of the Kyoto Protocol. *J. Environ. Econ. Manag.* **82**, 125–151 (2017). https://doi.org/10.1016/j.jeem.2016.11.003
17. Carsten, O. & Tate, F. Intelligent speed adaptation: accident savings and cost–benefit analysis. *Accid. Anal. Prev.* **37**, 407–416 (2005). https://doi.org/10.1016/j.aap.2004.02.007
18. Carsten, O. Lower speeds and Intelligent Speed Adaptation: what do they deliver for safety and CO2? Presentation slides (Institute for Transport Studies, Univ. Leeds, undated). https://www.zemo.org.uk/assets/presentations/Oliver%20Carsten%20-%20Institute%20of%20Transport%20Studies%20Leeds%20Univ.pdf
19. Jewell, J. et al. Limited emission reductions from fuel subsidy removal except in energy-exporting regions. *Nature* **554**, 229–233 (2018). https://doi.org/10.1038/nature25467
20. Rentschler, J. Incidence and impact: the regional variation of poverty effects due to fossil fuel subsidy reform. *Energy Policy* **96**, 491–503 (2016). https://doi.org/10.1016/j.enpol.2016.06.025
21. Krippendorff, K. Reliability in content analysis: some common misconceptions and recommendations. *Hum. Commun. Res.* **30**, 411–433 (2004). https://doi.org/10.1111/j.1468-2958.2004.tb00738.x
22. Nosek, B. A., Ebersole, C. R., DeHaven, A. C. & Mellor, D. T. The preregistration revolution. *Proc. Natl Acad. Sci. USA* **115**, 2600–2606 (2018). https://doi.org/10.1073/pnas.1708274114
23. Barford, A. & Ahmad, S. R. A call for a socially restorative circular economy: waste pickers in the recycled plastics supply chain. *Circ. Econ. Sustain.* **1**, 761–782 (2021). https://doi.org/10.1007/s43615-021-00056-7
24. Escobar, N., Haddad, S., Börner, J. & Britz, W. Land use mediated GHG emissions and spillovers from increased consumption of bioplastics. *Environ. Res. Lett.* **13**, 125005 (2018). https://doi.org/10.1088/1748-9326/aaeafb
25. Erradhouani, B., Coma, V., Sonnemann, G. & Loubet, P. Transition to bio-based plastic packaging reveals complex climate–biodiversity trade-offs. *Nat. Commun.* **17**, 3630 (2026). https://doi.org/10.1038/s41467-026-69016-9
26. Zheng, J. & Suh, S. Strategies to reduce the global carbon footprint of plastics. *Nat. Clim. Change* **9**, 374–378 (2019). https://doi.org/10.1038/s41558-019-0459-z
27. Morais, J., Corder, G., Golev, A., Lawson, L. & Ali, S. Global review of human waste-picking and its contribution to poverty alleviation and a circular economy. *Environ. Res. Lett.* **17**, 063002 (2022). https://doi.org/10.1088/1748-9326/ac6b49
28. International Energy Agency. *Iron and Steel Technology Roadmap* (IEA, 2020). https://doi.org/10.1787/3dcc2a1b-en
29. Watari, T. & McLellan, B. Decarbonizing the global steel industry in a resource-constrained future—a systems perspective. *Phil. Trans. R. Soc. A* **382**, 20230233 (2024). https://doi.org/10.1098/rsta.2023.0233
30. Jung, S., Kara, L. B., Nie, Z., Simpson, T. W. & Whitefoot, K. S. Is additive manufacturing an environmentally and economically preferred alternative for mass production? *Environ. Sci. Technol.* **57**, 6373–6386 (2023). https://doi.org/10.1021/acs.est.2c04927
31. Kellens, K. et al. Environmental dimensions of additive manufacturing: mapping application domains and their environmental implications. *J. Ind. Ecol.* **21**, S49–S68 (2017). https://doi.org/10.1111/jiec.12629
32. International Energy Agency. *Net Zero by 2050: A Roadmap for the Global Energy Sector* (IEA, 2021). https://doi.org/10.1787/c8328405-en
33. Wang, S. et al. Future demand for electricity generation materials under different climate mitigation scenarios. *Joule* **7**, 309–332 (2023). https://doi.org/10.1016/j.joule.2023.01.001
34. Sonter, L. J., Dade, M. C., Watson, J. E. M. & Valenta, R. K. Renewable energy production will exacerbate mining threats to biodiversity. *Nat. Commun.* **11**, 4174 (2020). https://doi.org/10.1038/s41467-020-17928-5
35. Rehbein, J. A. et al. Renewable energy development threatens many globally important biodiversity areas. *Glob. Change Biol.* **26**, 3040–3051 (2020). https://doi.org/10.1111/gcb.15067
36. Intergovernmental Panel on Climate Change. Summary for Policymakers. In *Climate Change 2022 – Mitigation of Climate Change* (Cambridge Univ. Press, 2023). https://doi.org/10.1017/9781009157926.001
37. Brannstrom, C., Leite, N. S., Lavoie, A. & Gorayeb, A. What explains the community acceptance of wind energy? Exploring benefits, consultation, and livelihoods in coastal Brazil. *Energy Res. Soc. Sci.* **83**, 102344 (2021). https://doi.org/10.1016/j.erss.2021.102344
38. Mang-Benza, C. & Baxter, J. Not paid to dance at the powwow: power relations, community benefits, and wind energy in M’Chigeeng First Nation, Ontario, Canada. *Energy Res. Soc. Sci.* **82**, 102301 (2021). https://doi.org/10.1016/j.erss.2021.102301
39. Schomberg, A. C., Bringezu, S. & Flörke, M. Extended life cycle assessment reveals the spatially-explicit water scarcity footprint of a lithium-ion battery storage. *Commun. Earth Environ.* **2**, 11 (2021). https://doi.org/10.1038/s43247-020-00080-9
40. Graham, J. D., Rupp, J. A. & Brungard, E. Lithium in the green energy transition: the quest for both sustainability and security. *Sustainability* **13**, 11274 (2021). https://doi.org/10.3390/su132011274
41. Banza Lubaba Nkulu, C. et al. Sustainability of artisanal mining of cobalt in DR Congo. *Nat. Sustain.* **1**, 495–504 (2018). https://doi.org/10.1038/s41893-018-0139-4
42. Calver, P. & Simcock, N. Demand response and energy justice: a critical overview of ethical risks and opportunities within digital, decentralised, and decarbonised futures. *Energy Policy* **151**, 112198 (2021). https://doi.org/10.1016/j.enpol.2021.112198
43. Sunter, D. A., Castellanos, S. & Kammen, D. M. Disparities in rooftop photovoltaics deployment in the United States by race and ethnicity. *Nat. Sustain.* **2**, 71–76 (2019). https://doi.org/10.1038/s41893-018-0204-z
44. Wekesah, F. M., Mutua, E. & Izugbara, C. O. Gender and conservation agriculture in sub-Saharan Africa: a systematic review. *Int. J. Agric. Sustain.* **17**, 78–91 (2019). https://doi.org/10.1080/14735903.2019.1567245
45. Fuss, S. et al. Negative emissions—Part 2: Costs, potentials and side effects. *Environ. Res. Lett.* **13**, 063002 (2018). https://doi.org/10.1088/1748-9326/aabf9f
46. Jindal, R., Swallow, B. & Kerr, J. Forestry-based carbon sequestration projects in Africa: potential benefits and challenges. *Nat. Resour. Forum* **32**, 116–130 (2008). https://doi.org/10.1111/j.1477-8947.2008.00176.x
47. Blom, T., Jenkins, A., Pulselli, R. M. & van den Dobbelsteen, A. The embodied carbon emissions of lettuce production in vertical farming, greenhouse horticulture, and open-field farming in the Netherlands. *J. Clean. Prod.* **377**, 134443 (2022). https://doi.org/10.1016/j.jclepro.2022.134443
48. Horst, M., McClintock, N. & Hoey, L. The intersection of planning, urban agriculture, and food justice: a review of the literature. *J. Am. Plann. Assoc.* **83**, 277–295 (2017). https://doi.org/10.1080/01944363.2017.1322914
49. Intergovernmental Panel on Climate Change. Industry. In *Climate Change 2022 – Mitigation of Climate Change* (Cambridge Univ. Press, 2023). https://doi.org/10.1017/9781009157926.013
50. Sevigné-Itoiz, E. et al. Energy balance and environmental impact analysis of marine microalgal biomass production for biodiesel generation in a photobioreactor pilot plant. *Biomass Bioenergy* **39**, 324–335 (2012). https://doi.org/10.1016/j.biombioe.2012.01.026
51. Wilson, M. H. et al. Algae-based beneficial re-use of carbon emissions using a novel photobioreactor: a techno-economic and life cycle analysis. *Bioenergy Res.* **14**, 292–302 (2021). https://doi.org/10.1007/s12155-020-10178-9
52. Ohlendorf, N., Jakob, M., Minx, J. C., Schröder, C. & Steckel, J. C. Distributional impacts of carbon pricing: a meta-analysis. *Environ. Resour. Econ.* **78**, 1–42 (2021). https://doi.org/10.1007/s10640-020-00521-1
53. Hoffman, S. J. et al. International treaties have mostly failed to produce their intended effects. *Proc. Natl Acad. Sci. USA* **119**, e2122854119 (2022). https://doi.org/10.1073/pnas.2122854119
54. Nordhaus, W. Climate clubs: overcoming free-riding in international climate policy. *Am. Econ. Rev.* **105**, 1339–1370 (2015). https://doi.org/10.1257/aer.15000001
55. Jones, S., Lyons, R. A., John, A. M. & Palmer, S. R. Traffic calming policy can reduce inequalities in child pedestrian injuries: database study. *Inj. Prev.* **11**, 152–156 (2005). https://doi.org/10.1136/ip.2004.007252
56. Morency, P., Gauvin, L., Plante, C., Fournier, M. & Morency, C. Neighborhood social inequalities in road traffic injuries: the influence of traffic volume and road design. *Am. J. Public Health* **102**, 1112–1119 (2012). https://doi.org/10.2105/ajph.2011.300528
57. Mishra, A. et al. Land use change and carbon emissions of a transformation to timber cities. *Nat. Commun.* **13**, 4889 (2022). https://doi.org/10.1038/s41467-022-32244-w
58. Simpson, S. et al. The Blue Carbon Cost Tool – understanding market potential and investment requirements for high-quality coastal wetland projects. *Front. Mar. Sci.* **12**, 1622255 (2025). https://doi.org/10.3389/fmars.2025.1622255
59. Friess, D. A. et al. Restoring blue carbon ecosystems. *Camb. Prisms Coast. Futures* **2**, e9 (2024). https://doi.org/10.1017/cft.2024.9
60. Karpowicz, D. A. et al. Mangrove-based carbon market projects: 15 considerations for engaging and supporting local communities. *Diversity* **16**, 574 (2024). https://doi.org/10.3390/d16090574
61. Schuerch, M., Mossman, H. L., Moore, H. E., Christie, E. & Kiesel, J. Invited perspectives: managed realignment as a solution to mitigate coastal flood risks – optimizing success through knowledge co-production. *Nat. Hazards Earth Syst. Sci.* **22**, 2879–2890 (2022). https://doi.org/10.5194/nhess-22-2879-2022

## Acknowledgements

This study received no funding. **[To be confirmed by the author.]**

## Author contributions

T.D. developed the framework, decided on the evidence rule and the test design, adopted the values and is responsible for the manuscript. The contribution of AI tools is described in the Methods.

## Competing interests

The author declares no financial competing interests. The author declares a non-financial competing interest: the author developed the SEC-J protocol and the lever catalogue to which it is applied and is responsible for all axis values reported here.

## Tables

### Table 1 | Axes and anchors

| Value | S: is the impact sufficient? | E: effort against realistic alternatives | C: free of contradiction? | J: who gains, who loses? |
|---:|---|---|---|---|
| 0 | no appreciable effect on the problem | clearly more costly than any reasonable alternative | direct, irresolvable contradiction | discriminates against or severely burdens disadvantaged groups |
| 0.25 | small fraction of the necessary contribution | more costly than most alternatives | severe conflicts, solvable only with great effort | clearly increases inequality |
| 0.50 | about half of the necessary contribution | average | relevant conflicts, solvable | neutral or mixed |
| 0.75 | large part of the necessary contribution, small gap | cheaper than most alternatives | minor friction, mostly compatible | noticeably improves the situation of disadvantaged groups |
| 1 | necessary contribution fully reached or exceeded | among the cheapest known ways to this goal | no recognisable conflicts, clear synergies | clearly improves the situation of disadvantaged groups, who participate |

Translated from the German rubric. J values below 0.50 trigger the veto.

### Table 2 | The 33 evidenced axis values and their sources

| Lever | S | E | C | J | Basis and sources |
|---|---:|---:|---:|---:|---|
| B07 Circular economy | – | – | – | 0.50 | **J:** relies on waste pickers in poverty; a socially restorative approach is possible [23] |
| B08 Biopolymers | – | – | 0.50 | – | **C:** land use and ecosystem damage against greenhouse gases; residues ease the conflict [24, 25, 26] |
| B10 Waste to resource | – | – | – | 0.50 | **J:** livelihoods of waste pickers depend on it; formalisation can help but often fails [27] |
| B11 Industrial transformation | – | – | 0.50 | – | **C:** clean electricity, scrap and CO₂ storage are scarce [28, 29] |
| B13 Local on-demand manufacturing | – | – | 0.50 | – | **C:** advantage mostly limited to small series [30, 31] |
| C11 Integration of renewable electricity | 0.75 | 0.75 | 0.50 | 0.50 | **S:** target share of 80% against almost 90% needed [32]; **E:** onshore wind 53% and solar 41% below fossil alternatives in generation cost; integration costs not included (IRENA 2025, https://www.irena.org/-/media/Files/IRENA/Agency/Publication/2025/Jul/IRENA_TEC_RPGC_in_2024_Summary_2025.pdf); **C:** materials demand and protected areas; solvable [33, 34, 35, 36]; **J:** benefits depend on participation, land rights and revenue; case studies only; close call [37, 38] |
| C12 Energy storage | 0.25 | – | 0.50 | 0.50 | **S:** target of 3 TWh is 19–25% of the need of 11.89–15.72 TWh in 2030 (IRENA 2017, https://www.irena.org/-/media/Files/IRENA/Agency/Publication/2017/Oct/IRENA_Electricity_Storage_Costs_2017_Summary.pdf); **C:** water scarcity and lithium mining [39, 40]; **J:** severe burden of artisanal cobalt mining on children; authors name formalisation and transparent supply chains as conditions; close call [41] |
| C13 Smart grids | – | – | – | 0.50 | **J:** demand response can promote justice or act regressively, depending on design [42] |
| C14 Decentralised supply | – | – | – | 0.50 | **J:** rooftop solar is unequally distributed by race and ethnicity (USA) [43] |
| D15 Regenerative agriculture | – | – | – | 0.50 | **J:** more income and food security for women, but more labour and risk of dispossession [44] |
| D16 Carbon sinks (soil, forest, biochar) | – | 0.75 | 0.50 | 0.50 | **E:** afforestation 5–50, soil 0–100, biochar 30–120 USD/t against 100–300 USD/t for BECCS and direct air capture [45]; **C:** afforestation competes with agriculture; reducible by land planning [45]; **J:** higher local incomes, but insecure land rights and loss of forest access [46] |
| D18 Urban agriculture | – | – | 0.50 | 0.50 | **C:** high electricity demand of vertical farms; does not apply to gardens [47]; **J:** benefits possible, but displacement and advantages for the better-off [48] |
| D19 Algae biorefinery | 0 | – | 0.25 | – | **S:** negligible share (about 0.002%) of direct industrial emissions [49]; **C:** photobioreactors mostly have a negative energy balance [50, 51] |
| H30 Financing mechanisms | – | – | 0.50 | – | **C:** subsidy removal without compensation raises poverty (Nigeria: by 3–4% on average); a uniform transfer fails in 16 of 37 states, a regionally tailored one prevents the rise; effects of carbon pricing vary by country [19, 20, 52] |
| H32 Global coordination | 0.25 † | – | – | – | **S:** pledges under the Paris Agreement, if fully implemented, give 12–15% by 2035 against 35% (2 °C) or 55% (1.5 °C) needed; upper bound, share due to coordination not isolated; no significant lasting effect found for Kyoto; treaties without sanctions mostly fail [15, 16, 53, 54] |
| I35 Intelligent speed adaptation (candidate) | 0.25 † | – | – | 0.75 | **S:** modelled fuel saving of 1–8% by road type against a 35% cut needed for 2 °C; upper limit, since a field trial found CO₂ between −5.8% and +2.8% [15, 17, 18]; **J:** lower speeds reduce child pedestrian injuries and inequality; sources concern traffic calming; close call [55, 56] |
| J01 Circular buildings | – | – | 0.50 | – | **C:** land demand of timber construction; solvable with strong governance [57] |
| K01 Mangrove restoration | – | 0.50 | 0.50 | 0.50 | **E:** protection 12, restoration 270 USD/t against the alternatives in the second source [45, 58]; **C:** land tenure and shrimp ponds; surmountable [59]; **J:** income and coastal protection, but communities often left out of carbon projects [60] |
| K02 Seagrass restoration | – | 0 | – | – | **E:** protection 2,370, restoration 2,430 USD/t, far above direct air capture [45, 58] |
| K04 Salt marsh protection and restoration | – | 0 | 0.50 | – | **E:** protection 400, restoration 1,300 USD/t, above direct air capture [45, 58]; **C:** farmland lost to managed realignment; solvable by joint planning [61] |

Order by code, not a ranking. † Weakly evidenced, worth pursuing (see Methods). "–" means not evidenced under the rule. Values are AI-assisted author judgements and have not been confirmed independently. USD/t refers to USD per tonne of CO₂; for K01, K02 and K04 only the CO₂ goal is compared, and coastal protection and fisheries are not included.

### Table 3 | Decision rule of the rater test

| No. | Criterion | Threshold |
|---:|---|---|
| 1 | Agreement on SEC-J over all 16 cases (Krippendorff's α, interval) | ≥ 0.667 (≥ 0.80: "reliable"); not computable counts as failed |
| 2 | Mean standard deviation between raters per case, on every axis | ≤ 0.20 |
| 3 | Mean of the levers above mean of the comparison cases | ≥ 0.10 and p ≤ 0.05 (exact one-sided permutation test) |
| 4 | Totals missing because of "?" | ≤ 25% |
| 5 | Agreement on SEC-J over the twelve levers only (α) | ≥ 0.667 |

Pass: 1 to 5 met. Coarse pass: 1 to 4 met, 5 not met. Otherwise: fail.

### Table 4 | Probe of the decision rule with five simulated raters

| Behaviour of the simulated raters | Pass | Coarse pass | Fail |
|---|---:|---:|---:|
| Same value everywhere (0.50, 0.75, 0.90 or 1.00) | 0% | 0% | 100% |
| 0.90 everywhere with small noise (0.05) | 0% | 0% | 100% |
| Each rater a different constant value | 0% | 0% | 100% |
| Random between 0.80 and 1.00 | 0% | 0% | 100% |
| Random between 0 and 1 | 0% | 0% | 100% |
| Raters agree, but cases randomly permuted | 4% | 1% | 95% |
| Levers broadly spread, noise 0.05 | 100% | 0% | 0% |
| Levers broadly spread, noise 0.10 | 79% | 21% | 0% |
| Author's former values, noise 0.05 | 1% | 99% | 0% |
| Author's former values, noise 0.10 | 0% | 100% | 0% |
| Two values only: levers 0.90, comparison cases 0.30 | 0% | 100% | 0% |

100 runs per scenario; one run where the scenario contains no randomness.
