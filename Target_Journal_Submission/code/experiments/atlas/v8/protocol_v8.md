# Plan v8 (pre-specified; committed before any v8 result is computed): atlas-informed recalibration with few local people

## Motivation
The within-site burn-in (order statistic, plan v5 H4) needs about 100 unlabelled local people and is a known rule. The
atlas measures how far healthy populations shift a classifier's score distribution. We test whether that knowledge
lets a site reset its cut-off reliably from far fewer people.

## Methods (one classifier c; alpha = 0.10; healthy-only burn-in, pi_max = 0)
- Training reference: out-of-fold logit scores of training controls, S0 (refit exactly as atlas_v5.py; the cut-off t
  must equal the atlas cut-off). m0 = median(S0).
- Population shift: delta_q = median(atlas scores of all healthy people in population q) - m0, atlas refit scoring
  (atlas_rows_v5), full set, populations with n >= 20.
- Rules, given N burn-in scores B from the evaluated population p:
  - OS (status quo, as H4): the k-th smallest of B, k = ceil((N + 1)(1 - alpha)); if k > N, flag nobody.
  - SHIFT: t + (median(B) - m0).
  - EB (new): t + mu + w (median(B) - m0 - mu), where mu and s2 are the mean and variance of delta_q over all OTHER
    populations q != p (leave-one-population-out, so the evaluated population never informs its own prior), and
    w = s2 / (s2 + v / N) with v = (pi / 2) var(B) (large-sample variance of a median times N).
  - PRIOR (N = 0): t + mu.
- Designs and populations: identical to plan v5 H4 (analyse_v5.py): full-set populations with >= 120 people for that
  classifier; accession design (burn-in = the first N of the first 100 in accession order, evaluation = everyone after
  the first 100); covariate designs for age and BMI where >= 80% recorded (burn-in = N drawn from the lower half, 200
  draws, seed crc32 of classifier and population as in H4; evaluation = upper half). N in {20, 50, 100}.
- Outcome: |FPR - 0.10| on the evaluation people, averaged per unit, then per classifier (as H4).

## Hypotheses
- H1 (primary): at N = 20, EB has a lower mean error than OS. Supported if EB is better for >= 21 of 28 classifiers AND
  the population-clustered bootstrap 95% CI (2,000 resamples of populations, seed 100) of the relative error reduction
  (1 - EB/OS, pooled over classifiers) excludes 0. Falsified if EB is better for <= 14 of 28 or the point estimate <= 0.
  Otherwise inconclusive. Test: Wilcoxon signed-rank over the 28 classifiers (two-sided).
- H2: EB at N = 20 is non-inferior to OS at N = 100: the upper end of the clustered 95% CI of (error EB20 - error OS100)
  is below 0.01 (one percentage point). One-sided bootstrap P for the difference >= 0.01.
- H3 (secondary, no test): share of units with FPR > 0.15 for EB20, OS20, OS100.
- Multiplicity: Holm over H1 and H2.
- Secondary (reported, not tested): SHIFT without shrinkage; PRIOR alone; N = 50; strict set only.

## What would count against the method
H1 falsified, or EB no better than SHIFT (the atlas prior adds nothing), or PRIOR alone as good as EB (local data add
nothing). Any of these is reported as such.

## Known limits (stated before running)
Healthy-only burn-in; location-shift model (scale changes are not modelled); within-site splits keep the laboratory
fixed; the prior comes from the same resource (leave-one-population-out limits but does not remove shared pipeline
effects).
