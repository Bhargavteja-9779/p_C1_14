29 November 2026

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
  fails across sites and costs sensitivity). The atlas and these procedures are implemented in a tested Python tool (fprcal), available on request.

We believe the work suits *iMeta*'s readership in microbiome data science and translation: it changes what benchmark
papers should report (the false-positive rate per held-out population, next to AUROC), what developers should check
(the geographic case mix of training data) and what a site should do before using a published cut-off.

All data are public. Confirmatory analyses followed time-stamped plans committed before they were run; we report the
hypotheses that failed and label every post hoc analysis. The code, analysis plans, per-person scores and the fprcal tool
are available from the corresponding author on reasonable request, and every result in the manuscript can be regenerated
from them.

This manuscript has not been published and is not under consideration for publication elsewhere. Both authors have
approved the submission. The authors declare no competing interests, and the work received no specific funding.

Sincerely,

Ragavan K (corresponding author), on behalf of P. N. Bhargav Teja

School of Computer Science and Engineering

Vellore Institute of Technology, Vellore-632014, Tamil Nadu, India

E-mail: ragavan.k@vit.ac.in
