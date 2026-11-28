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
5–15% in 70% of classifier–population pairs, against about 15% expected by chance, and a higher AUROC did not mean a smaller spread. The
heterogeneity remains when populations are scored with the cross-validation models behind the cut-off instead of the
released (refitted) model, although the most extreme values shrink.

The Letter makes three contributions:
- **An atlas.** Extending the SIAMCAT benchmark of cut-off transfer between case–control studies, a cross-disease,
  cohort-by-cohort map of the false-positive rate of fixed-cut-off microbiome
  tests in healthy general populations, with heterogeneity statistics and prediction intervals for a new population.
- **An audit of three released indices.** In its own East Asian training studies, the Gut Microbiome Wellness Index 2
  labelled a median of 64% of healthy people per study as non-healthy, against 12% elsewhere, and a pre-specified audit
  of its predecessor, the Gut Microbiome Health Index, found the same pattern in a second model trained largely on the
  same studies (67% vs 21%). A third pre-specified audit, of MHI-A, an index trained on independent US clinical-trial
  data, found it well calibrated overall (6.9% flagged) but flagging 0% to 55% of healthy people by population, with
  different populations over-flagged than by GMWI2. Retraining the published GMWI2 recipe reproduced
  the effect and linked it to the geographic make-up of the training data; we state clearly that this is a property of
  the models, not evidence about East Asian microbiomes. GMHI could not be transferred to newer profiles, and on the
  same samples the share flagged rose from 23% to 43% between profiler versions (post hoc).
- **A practical check for sites.** A known order-statistic rule applied to 100 unlabelled local people cut the
  false-positive-rate error by 62% within sites in retrospective non-random splits, failed across sites, and costs
  sensitivity. Twenty local people already cut the error by 41%. Two pre-specified attempts to let the atlas stand in
  for local data failed, because populations reshape the upper tail of the score distribution, not only its centre. We release the atlas, the 14 LASSO classifiers and these procedures as a tested Python tool (fprcal).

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
