# Submission report: manuscript v24 for iMeta (Letter / Short Communication)

**Title:** Gut-microbiome disease classifiers set for a 10% false-positive rate miss it in most healthy populations

## 1. What the paper shows
1. **Atlas and portability interval.** 28 classifiers (14 diseases), cut-off set for a 10% false-positive rate (FPR),
   scored in 36 groups of healthy adults (6,525 people, 20 countries). 70% of classifier–population pairs fall outside
   5–15%, against 25% expected even allowing for cut-off uncertainty (63% vs 18% after centring each classifier on its own
   pooled FPR). A higher AUROC did not mean a smaller spread. The 95% prediction interval ("portability interval") is
   proposed as a reportable benchmark number.
2. **Three released indices.** GMWI2 and GMHI (shared training data) mislabel most healthy people in their own East Asian
   training studies; retraining links this to training case mix. MHI-A, trained on independent data (plan v9), is
   calibrated overall (6.9%) but flags 0–55% by population, mostly different populations from GMWI2 (ρ = −0.13).
3. **Tail principle and local fix.** Populations reshape the upper tail of the score distribution, so borrowed cut-offs
   and two pre-specified atlas-informed burn-ins (plans v8, v8b) failed. A known order-statistic burn-in on 100 unlabelled
   local people cut the within-site error by 62% (20 people: 41%). Released as `fprcal`.
4. **Reproducibility.** One script reruns everything from a fresh clone: 117/117 result files identical, all manuscript
   numbers match, 7/7 figures pixel-identical.

## 2. Review history (blind reviewers, 10-point scale; scorecard total /100, benchmark P75 total 69.25)

| Round (version) | Statistics | Novelty | Editor | Totals /100 | Status |
|---|---|---|---|---|---|
| r12 (v14) | 8 | 8 | 7.5 | 76 | minor |
| r16 (v17) | — | — | ready after minor changes | 77 | clarity below P75 |
| r17 (v18) | — | — | send to review | 73 | clarity, reproducibility below P75 |
| r18 (v19) | — | — | minor | 76 | clarity below P75 |
| r19 (v20) | 7 minor | 8 minor | 7 minor | 72 / 77 / 73 | fold-model issue found |
| **r20 (v21)** | **7.5 minor** | **8 minor (no MAJOR)** | **7 minor** | **75 / 78 / 74** | second clean panel in a row |
| r21 (v22 draft) | — | — | minor (clarity check) | 75 | 4 required wording items, all done in final v22 |
| r22 (v23: + v8/v8b, MHI-A) | 7 minor | 7 minor | 7 minor | 69 / 72 / 73 | Poyet credit, stricter nulls, reframing; done in v24 |

v24 answers the r22 items (`reviews/round_22_triage.md`); v24 itself has not been re-scored.

## 3. Against the benchmark (P75 of 12 published iMeta papers on the same 10 dimensions)
In r20, all three reviewers put 9 of 10 dimensions at or above P75. **Clarity** was scored 7, 8 and 6 against a P75 of
7.25: one reviewer above, two at or below. A blind clarity check of the v22 draft (r21) again gave 7; its four required items
(highlight wording, a "Here we" opening with both headline numbers, percent notation, fewer numbers in the burn-in
section) are done in the final v22 and have not been re-scored. Reproducibility is held back mainly by the private repository.

## 4. Acceptance assessment
Reviewers' estimates: about 45% (range 35–55%) if the repository is public and the developers have had a right of
reply; about 30% otherwise. For: clear practical message, field-wide data, released-index audit (novelty reviewers
found no prior report), honest reporting of failed hypotheses and post hoc checks, a tested tool. Against: the
spectrum effect and the recalibration rule are known; the two indices share training data; all site results are
retrospective; the Letter is statistically dense. These are model-based estimates from simulated reviews, not a
guarantee.

## 5. Author actions before submission
See README.md. In addition, the AI-use statement must describe the simulated editor/reviewer checks that plans v6 and v7
name as their motivation (SI S5).
