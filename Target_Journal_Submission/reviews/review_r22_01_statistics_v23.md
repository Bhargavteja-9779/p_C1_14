# Review r22-01 — Reviewer 1 (methods and statistics), manuscript v23

## Summary
The Letter scores 28 fixed-cut-off gut-microbiome classifiers (14 diseases) in 36 strict healthy populations (6,525
people). It audits three released indices (GMWI2, GMHI, MHI-A), tests a case-mix explanation by retraining, and tests a
local burn-in cut-off. Plans are time-stamped. Failed hypotheses are reported. Post hoc work is mostly marked with †.
The statistics are generally sound and unusually transparent. My concerns are about the headline null model, a few
claims that go beyond the evidence, and how adjusted and raw P values are reported.

## Numbers checked against result files (28 checks; all match unless noted)
- 70% out of band (v5 posthoc_r20_numbers oob_all 0.698); 15% chance (0.157); 65% for AUROC >= 0.65, 558 pairs; 85% for AUROC < 0.6.
- 489 LASSO pairs; 45% > 0.15; 24% < 0.05 (numbers_v11).
- Max FPR 0.87 at n >= 100 (posthoc_r20_perfold range_n100 0.873); PI upper 0.81 (pi_hi_lasso 0.809).
- Spearman rho -0.06, CI -0.42 to 0.32, P 0.76; fold-model rho 0.41, P 0.032; fold-model out of band 65%.
- I2 median 0.94, 28/28 >= 0.5 (v5_summary).
- Population variance share 17% gross, 20.2% net; RF 7.5% (h2_sampling_v13).
- Burn-in 10.1 -> 3.8 pp, -62%, cluster CI 51-70%, 13/13 populations (h4_cluster_ci_v11; posthoc_r18_checks).
- N = 20: -41%; N = 50: -54% (posthoc_v8_numbers). Median-shift fixes ~45% of error (0.128 -> 0.070; "about half").
- v8/v8b failed (EB 13/28; -1%, CI -10 to +10).
- GMWI2: 64% vs 12%, 13 vs 31 studies, P 5.3e-7 two-sided; range 0-84%; alpha 0.208; 12/15 out of band, 9% expected; 8 below, 4 above.
- GMWI2 unseen East Asian P 0.020 strict, 0.065 full.
- Case mix 62% vs 20%, OR 6.7; top-five taxa 39%; B. plebeius 72% vs 17%; CAG_167 2% vs 28%.
- Retraining: 10,986 people, gap 0.52 -> 0.06, -88%, corrected CI 41-149%; other median 0.19 -> 0.22.
- GMWI2 burn-in 0.21 -> 0.04, -79%, CI 64-85%.
- GMHI: 67% vs 21%, P 0.00067; 83% shared samples; 23% -> 43% on 2,190 samples.
- MHI-A: 6.9% overall; 0-55%; 26/36 out of band, 26% expected; rho -0.13.
- Sensitivity 0.46 -> 0.245, training-cut FPR 0.29 (deploy_v4_cc_summary, N = 100).
Mismatches are listed as minor concerns 2, 3 and 5 below.

## MAJOR concerns
1. **The 15% chance benchmark is too optimistic.** It assumes each cut-off is exactly calibrated and that only
   population sampling adds noise. But every cut-off is an estimated 90th percentile from finite out-of-fold controls,
   often a single cohort. The refit-vs-cut-off mismatch also adds classifier-level offsets. For example, the IGT LASSO
   pooled FPR is 0.42, so nearly every population falls out of band for a reason that has nothing to do with
   population. The classifier factor explains 21% (LASSO) and 46% (RF) of variance. The "70% vs 15%" headline therefore
   mixes global miscalibration with population dependence. Please (a) add cut-off estimation error to the null, for
   example by bootstrapping the training controls, and (b) report the out-of-band share after centring each classifier
   on its pooled FPR. I² and the pair component (48%) support the population claim. The 70% headline on its own does not.
2. **Including near-chance classifiers inflates the headline.** Seven classifiers have AUROC < 0.6, and three are
   below 0.5. These tests would never be deployed. Several extremes come from them (PI 0.81 is IGT LASSO, AUROC 0.54).
   The main text should give the AUROC >= 0.65 figure (65%, 16 classifiers) next to 70%. It should also quote extremes
   from deployable classifiers.
3. **Post hoc fold-model result is over-read.** "Better classifiers were, if anything, less portable" rests on
   rho = 0.41, P = 0.032. This is post hoc, unadjusted, one of three scoring variants, and the mean-logit ensemble gives
   rho = 0.23, P = 0.23. Remove the sentence or state it as a non-replicated observation.
4. **MHI-A geography is stated as a negative.** "It did not over-flag East Asian populations" contradicts the data: the
   East Asian median was 0.10 vs 0.05 (n = 8; one-sided P = 0.22). This is absence of evidence. Write "showed no
   significant East Asian excess (0.10 vs 0.05, P = 0.22)".

## MINOR concerns
1. Raw and Holm-adjusted P values are mixed without labels. P = 2 x 10^-12 (GMWI2) and 2 x 10^-10 (MHI-A) are
   Holm-adjusted (raw 6 x 10^-13, 9 x 10^-11). P = 5 x 10^-7 is raw. Label each one, and give sidedness in the text.
2. "75% of the individual population splits improved, meeting the pre-specified criterion": the unit share is 74.6%,
   and the criterion was at classifier level (28/28). Rewrite so the 74.6% is not read as meeting a 75% threshold.
3. The burn-in "about 5%" chance of FPR > 0.15 is theoretical. In the three case-control cohorts at N = 100 the
   empirical exceedance was 9.6% (deploy_v4_cc_summary p15). Report both.
4. The G4 P value: SI S2 says 2,000 bootstrap resamples. holm_v6_v13.json says 0 of 5,000 draws. Make these agree.
   A bootstrap share <= 0 is not a proper P value; report the CI instead.
5. The Spearman CI uses Fisher z on 28 classifiers that are not independent (LASSO and RF share diseases and data).
   Use a disease-clustered bootstrap or say that the CI is optimistic.
6. Logit-scale τ is unstable when pooled FPR is near 0 (IGT RF 0.008). This affects Figure 1D. Add a check on the FPR scale.
7. The GMHI reproducibility gate passed as pre-specified (r = 0.80, 101 samples) and was overturned post hoc (r = 0.795,
   2,190 samples). Withholding positive results is conservative, but the main text should say plainly that the gate
   passed first.
8. The strict population set and East Asian contrasts were post hoc. The main text says so. The highlights quote 41% at
   N = 20 (post hoc) without a label.
9. The sensitivity cost rests on three cohorts with no interval. Give per-cohort values.
10. Repository URL and DOI are placeholders. The cover letter notes an unseeded solver. Fix the seed before release.

## Novelty (the authors' stated aim)
The spectrum effect and the SIAMCAT cut-off transfer result are known, and the burn-in rule is admitted to be standard.
The new parts are the healthy-population atlas with prediction intervals, the index audits, and the retraining test of
case mix. To strengthen novelty: (a) run DEBIAS-M or MMUPHin and report the FPR they deliver, which the conclusion
asks of others; (b) audit published disease classifiers with released weights (not only wellness indices); (c) show
how many published "specificity" claims would fail the local binomial check; (d) give a quantitative rule for when
the atlas prediction interval alone justifies local re-setting. Item (a) would most change the paper's contribution.

## Scorecard (my score / benchmark P75)
| # | Dimension | Score | P75 |
|---|---|---|---|
| 1 | Biological/clinical significance | 8 | 8.0 |
| 2 | Scale and breadth | 7 | 8.0 |
| 3 | Novelty vs prior art | 6 | 7.0 |
| 4 | Rigor and statistics | 7 | 7.25 |
| 5 | External validation | 7 | 7.0 |
| 6 | Resource/tool value | 6 | 5.75 |
| 7 | Figure quality | 7 | 7.0 |
| 8 | Clarity and writing | 7 | 7.25 |
| 9 | Reproducibility | 7 | 7.25 |
| 10 | Actionable insight | 7 | 7.0 |
| | Total | 69 | 69.25 |

Figures checked (1-3, S1-S3): values agree with the files. Figure 1B is dense, but its legend is adequate.

## Decision
Score 7/10. Decision: minor revision (Major concerns 1-4 need text changes and one re-analysis, not new data).
