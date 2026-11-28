# Plan v8b (pre-specified; committed before any v8b result): shrink the local TAIL shift toward the atlas

## Why (after plan v8 failed)
Plan v8 H1 was falsified (EB on the median shift worse than the order statistic at N = 20). A post hoc diagnosis
(`posthoc_v8_tailshift.py`) showed that populations change the upper tail of the healthy score distribution, not only
its centre: even the exact population median shift leaves a mean FPR error of 0.070. This is the second and last
variant of the atlas-informed idea we will try (variants_tried: v8 EB-median, v8b EB-q90).

## Method (same classifiers, populations, designs, N in {20, 50, 100}, outcome and bootstrap as plan v8)
- d90_q = q90(all healthy scores in population q) - t, for every full-set population q with n >= 20 (atlas refit scores).
- Sampling noise of a local 90th percentile: for each other population q and each N, draw N people 200 times
  (seed crc32 of classifier, population and N) and take the variance of q90(draw) - q90(population); v_N = mean over q, using only populations with at least 2N people.
- EBQ (new): cut-off = t + mu + w (q90(B) - t - mu), with mu, s2 the mean and variance of d90_q over populations q != p
  (leave-one-population-out) and w = s2 / (s2 + v_N), v_N also leave-one-population-out. q90 = numpy default quantile.
- Comparators: OS (order statistic, as H4) and PRIOR90 (t + mu).

## Hypotheses (Holm over H1b and H2b)
- H1b (primary): at N = 20, EBQ has lower mean error than OS: supported if better for >= 21/28 classifiers AND the
  population-clustered 95% CI of the relative reduction excludes 0; falsified if <= 14/28 or point estimate <= 0;
  otherwise inconclusive. Wilcoxon signed-rank over classifiers (two-sided).
- H2b: EBQ at N = 20 non-inferior to OS at N = 100 (upper CI of the difference < 0.01).
- Secondary, no test: tail share FPR > 0.15; N = 50; strict-set populations.
If H1b fails, the atlas-informed burn-in is abandoned and both failures are reported.
