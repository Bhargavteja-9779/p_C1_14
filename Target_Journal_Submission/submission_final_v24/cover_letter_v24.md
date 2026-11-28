# Cover letter

[Date]

To the Editors, *iMeta*

Dear Editors,

We submit our Letter, "Gut-microbiome disease classifiers set for a 10% false-positive rate miss it in most healthy
populations", for consideration in *iMeta*.

Gut-microbiome classifiers are validated by AUROC across cohorts, but a test in use needs one cut-off, and its
false-positive rate decides how many healthy people are referred for follow-up, for example to colonoscopy. We measured
that rate for 28 classifiers of 14 diseases in every eligible healthy adult population in curatedMetagenomicData
(36 groups, 6,525 people, 20 countries). At a cut-off set for a 10% false-positive rate, the realised rate fell outside
5–15% in 70% of classifier–population pairs, against 25% expected even allowing for the uncertainty of each cut-off.

Beyond the SIAMCAT benchmark of cut-off transfer between case–control studies, the Letter reports three findings that
we believe are new:
- **Portability is not predicted by AUROC.** Every classifier's false-positive rate varies across healthy populations
  far beyond chance, and a higher AUROC did not mean a smaller spread. We propose the 95% prediction interval for a new
  population, a "portability interval", as a number benchmarks can report.
- **Released gut-health indices mislabel healthy populations, and each picks different ones.** GMWI2 and its
  predecessor GMHI labelled a median of 64% and 67% of healthy people in their own East Asian training studies as
  non-healthy (12% and 21% elsewhere); retraining linked this to the geographic make-up of the training data. Poyet et
  al. had applied GMHI across industrialised and non-industrialised populations; we add the within-training-data
  pattern, its size and a test of its cause. A third index trained on independent data (MHI-A) was calibrated overall
  but flagged 0% to 55% of healthy people by population, mostly different populations from GMWI2. These are
  properties of the models, not evidence about the health of any population.
- **The error lives in the local tail, so only local data fix it.** Populations reshape the upper tail of the score
  distribution, so borrowed cut-offs and two pre-specified attempts to let the atlas stand in for local data failed.
  A known order-statistic rule on 100 unlabelled local people cut the error by 62% within sites (retrospective; it
  fails across sites and costs sensitivity). We release the atlas and these procedures as a tested Python tool (fprcal).

We believe the work suits *iMeta*'s readership in microbiome data science and translation: it changes what benchmark
papers should report (the false-positive rate per held-out population, next to AUROC), what developers should check
(the geographic case mix of training data) and what a site should do before using a published cut-off.

All data are public. Confirmatory analyses followed time-stamped plans committed before they were run; we report the
hypotheses that failed and label every post hoc analysis. Code, plans, per-person scores, figure source data and the
tool are available at [GitHub URL; Zenodo DOI]. A logged fresh-clone rerun reproduced the earlier three-disease
pipeline file for file, a later refit of all 28 atlas classifiers reproduced the atlas scores exactly, and every
submitted figure rebuilds pixel for pixel from its script. One post hoc analysis gives slightly different numbers on
rerun because its solver was unseeded (Supporting Information S6).
[Authors: state here that the GMWI2 and GMHI developers were sent the audits and given the opportunity to comment.]

This manuscript has not been published and is not under consideration elsewhere. All authors approved the submission.
[Competing interests: authors to confirm.]

Suggested reviewers: [authors to add, e.g. experts in microbiome diagnostics and diagnostic-test evaluation with no
conflict of interest].

Sincerely,

[Corresponding author name, affiliation, email]
