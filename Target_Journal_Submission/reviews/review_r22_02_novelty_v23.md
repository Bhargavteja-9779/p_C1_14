# Review r22-02 (Reviewer 2: novelty and related work), manuscript v23

## Summary

The Letter scores 28 microbiome disease classifiers, each with a cut-off set for a 10% FPR, in 36 healthy adult
populations. It reports how far the FPR spreads, audits three released gut-health indices (GMWI2, GMHI, MHI-A),
links the GMWI2 East Asian over-flagging to training case mix by retraining, and tests a known order-statistic
(split-conformal) cut-off reset on unlabelled local people. I read the manuscript, SI (S1, S2, S4, S5), highlights,
cover letter and all nine figure images. I ran web searches for close prior work.

## What is new and what is not

Not new, and the authors say so:
- The spectrum effect itself [8, 9].
- Cut-off transfer failure between microbiome studies. SIAMCAT [10] set a 10% FPR cut-off and measured it on
  external controls. It also proposed control augmentation, which the authors test and which fails here (S4).
- Regional limits of healthy reference ranges (He 2018 [11]).
- The site fix. It is a split-conformal / order-statistic quantile [25, 26], close to NP ranks [28] and to
  label-free operating-point correction in imaging [14]. The text says "The rule is not new". This is fair and well
  calibrated.
- Prediction intervals and I² for model performance across settings [30, 31].

New, as far as I can find:
- A cross-disease atlas of the realised FPR at a fixed cut-off in healthy general populations (not other studies'
  controls), with heterogeneity and prediction intervals for a new population. I found no published equivalent.
- The finding that AUROC does not predict the FPR spread. This is a useful negative result, but the CI is wide
  (−0.42 to 0.32), so it is "no evidence of a link", not "no link".
- The stratified audit of GMWI2 and GMHI on the developers' own training data, with a pre-specified retraining test
  of the case-mix cause. I found no paper that reports the East Asian pattern for these indices.
- The pairing of GMWI2 with MHI-A, showing that the set of mislabelled populations depends on the index.
- The negative result that atlas borrowing (median or upper-tail shift) cannot replace local data (S8). Useful
  and rarely reported.

Overall this is a new combination of known ideas, with a partly expected main result and two clearly new
sub-results (the index audits and the AUROC/FPR decoupling). On the anchors this is about 6-7 for novelty.

## MAJOR concerns

1. **Poyet et al. 2026 [12] is under-credited.** The manuscript cites [12] only for "predictors trained on
   industrialised populations were uninformative elsewhere, although no per-population FPR was reported". Public
   summaries of that Cell paper (and its bioRxiv preprint, 2025.10.20.683358) say it also tested the portability of
   GMHI itself. GMHI performed poorly in non-industrialised populations; the median GMHI was zero in six countries
   because its marker species were rare or absent, and the authors stress that the participants were healthy. That
   is a direct precedent for the claim "released indices mislabel healthy populations", and for the MHI-A result in
   rural Madagascar and Cameroon. The authors must (a) read [12] in full, (b) state plainly that Poyet et al. already
   showed a released health index (GMHI) fails in non-industrialised healthy groups, and (c) recast their own index
   contribution as what remains new: the East Asian pattern inside the developers' own training data, the size of the
   effect per study, the replication across GMWI2 and GMHI, the case-mix retraining test, and the finding that a
   third index fails in different populations. The section heading and Highlights read as if the index failure
   itself is new. That needs to change.

2. **Relation to the GMWI2 and GMHI papers' own reporting.** The East Asian result is computed from the developers'
   published per-sample scores. The authors should say whether the GMWI2 [20] and GMHI [22] papers reported
   per-study or per-region accuracy, and whether they discussed region. If per-study accuracy was in their
   supplements, the novelty is the stratification and test of cause, not the discovery of the numbers. One sentence
   would fix this. The cover letter also leaves a placeholder about informing the developers; that should be done
   before submission, since the audit names their models.

## MINOR concerns

1. "With fold-model scoring the correlation was even positive (ρ = 0.41)†, so better classifiers were, if anything,
   less portable." This is post hoc and has no CI in the main text. Soften to "we saw no sign that better
   classifiers were more portable".
2. Highlight 2 ("A higher AUROC did not mean a more stable false-positive rate") should add "in our data" or give the
   CI, to match the width of the evidence.
3. The SIAMCAT paragraph is fair. But "roughly doubled the false positives" should cite the specific figure or table
   in [10] so readers can check it.
4. Related microbiome work on non-specific disease signals (e.g. Duvallet et al. 2017, Nat Commun, shared
   non-specific responses across diseases) bears on why disease classifiers flag healthy people. One clause and a
   citation would place the atlas better. Batch/protocol work (e.g. Sinha et al. 2017 MBQC) supports the
   "population includes sample handling" caveat.
5. The label-shift literature (prior-shift correction [27]) assumes the class-conditional distribution is fixed. The
   authors show the opposite (populations reshape the healthy upper tail). Say this explicitly; it is why prior-shift
   methods are not enough and sharpens the novelty of S8.
6. Novelty of the tool. fprcal is useful, but its core rule is a standard quantile. Describe it as a convenience
   implementation plus the atlas, as the cover letter mostly does.
7. Reference [13] (CRC-TrustBench, 2026, with a correction) and [17] are recent. Check that their claims as cited
   (calibration loss across countries; metadata deposition) match the published versions.
8. Repository URL and DOI are placeholders; these must be filled for the reproducibility claims to hold.

## Is credit fair, and are novelty claims calibrated?

Mostly yes. The introduction credits the spectrum effect, SIAMCAT, He 2018, imaging drift and laboratory reference
verification. The site rule is openly called not new. The four-way "we extend SIAMCAT" sentence is accurate. The
one clear gap is Poyet et al. on GMHI (Major 1). After that fix, the claims would be well calibrated.

## Scorecard (my score / P75)

| # | Dimension | Score | P75 |
|---|---|---|---|
| 1 | Biological / clinical significance | 8 | 8.0 |
| 2 | Scale and breadth of data | 8 | 8.0 |
| 3 | Novelty vs prior art | 6 | 7.0 |
| 4 | Methodological rigor and statistics | 8 | 7.25 |
| 5 | External validation / cross-cohort | 8 | 7.0 |
| 6 | Resource / tool value | 7 | 5.75 |
| 7 | Figure quality and visual story | 7 | 7.0 |
| 8 | Clarity, framing and writing | 7 | 7.25 |
| 9 | Reproducibility and openness | 7 | 7.25 |
| 10 | Actionable insight / mechanism | 7 | 7.0 |
| | Total | 73 | 69.25 |

Novelty (6) sits below P75 because the core phenomenon is anticipated by SIAMCAT and He 2018, the fix is known, and
part of the index story is anticipated by Poyet et al. It would reach 7 once the index contribution is reframed
around what is truly new (own-training-data East Asian pattern, two-model replication, case-mix retraining, and
index-specific failure sets).

## Decision

Overall score: 7/10. Decision: minor revision (conditional on fixing the Poyet et al. credit and the developer-paper
comparison).
