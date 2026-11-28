# Review R22-03 (handling editor: clarity, fit, reproducibility, ethics), manuscript v23

## Summary
The Letter scores 28 gut-microbiome classifiers (14 diseases) in 36 healthy adult populations (6,525 people, 20 countries) at a cut-off set for 10% FPR. In 70% of pairs the FPR falls outside 5-15%. Three released health indices are audited (GMWI2, GMHI, MHI-A). A known order-statistic burn-in on 100 unlabelled local people cuts within-site FPR error by 62%, but it fails across sites. The question matters for translation, the data are broad, and the authors report failed hypotheses openly. The paper fits iMeta. My concerns are about readability, novelty framing and some loose ends in the reproducibility package. I checked key numbers against result files: 10.1 to 3.8 pp, 28/28 classifiers and rho = -0.06 match `v5/results/v5_summary.json`.

## Clarity and readability
- **Number density.** The main text has about 2,300 words and about 200 numerals, roughly one every 12 words. Some paragraphs give five or six statistics in a row (the GMWI2 and MHI-A paragraphs, the retraining paragraph). A broad reader loses the thread. Keep one headline number per paragraph and move the rest to the legends or the SI.
- **Daggers.** 13 dagger marks (post hoc) sit in the main text. This is honest, but it fragments the reading. A short sentence ("post hoc results are marked dagger") plus a list in S5 would be enough, with daggers kept only on claims that carry the argument.
- **Length.** The body is long for a Letter. The editor should check it against the current iMeta Letter limit. The GMHI profiler-version paragraph and the cross-validation/refit paragraph could move to the SI with one sentence left.
- **Headings.** The finding-sentence headings work well. "A site can check and reset its own cut-off" overstates a little, because the cross-site test failed and the rule costs sensitivity (46% to about 25%). Consider "...but only with its own local data".
- **Graphical-abstract summary.** It packs eight numbers into five sentences. Cut it to three claims.
- **Variance decomposition.** The text says only that population explained "less than our pre-stated 20%". Table S3 shows population about 17% (LASSO) and 7% (RF), with the pair-level residual largest. That residual is the main reason a site must measure locally. State the shares in one line.
- **Figure 2D legend.** "Relative reduction 88%, 95% CI 41-149%" will puzzle readers. Say in plain words that an upper limit above 100% means the gap can reverse.

## Figures
- Figure 1 is strong: map, heatmap, prediction intervals and AUROC versus tau tell the story. The 36 rotated column labels are small at print width. The two colour bars (false-alarm index and FPR) use the same blue-red ramp for different quantities, so give the map its own palette.
- Figure 2 is clear. Panel D diamonds show 0.71 for pooled East Asian studies, while the text and panel A give a median of 64%. These are different data (retrained model versus the developers' scores). Say so in the legend so readers do not see a mismatch.
- Figure 3A works. Figure 3B rests on three cohorts with no interval, and the legend says so. Good.
- Figure S3B has no colour legend of its own.
- The graphical abstract file is named v22 inside the v23 package. Check that this is intended.

## Novelty and framing
SIAMCAT [10] already showed that external controls roughly double the FPR at a 10% cut-off. The burn-in rule is a known conformal quantile, and the authors say so. The new parts are the healthy-population atlas with prediction intervals, the finding that AUROC does not predict FPR stability, the index audits, and the tail-shape explanation for why the atlas cannot stand in for local data. To sharpen novelty for a broad reader:
1. Lead with what was not known: released health indices mislabel whole healthy populations, and which populations depends on the index (GMWI2 versus MHI-A, rho = -0.13).
2. Raise the tail-shape result (an exact median shift fixes only about half the error) to a stated principle. It is the most general and least anticipated finding.
3. Offer the per-classifier prediction interval as a reporting unit ("portability interval") that benchmarks can adopt. This turns the atlas into a standard, not only an observation.
4. Move the SIAMCAT contrast into one crisp sentence early, so reviewers see the increment at once.

## Validity points that affect readability
- 9 of the 14 tests are trained on one cohort, some with few controls (hypertension: 41). The out-of-fold 90th percentile is then uncertain before deployment. Seven classifiers have AUROC below 0.6. The main 70% figure should be shown with these excluded, or with the training-cohort count as a stratifier, in one sentence.
- "East Asian" and "non-westernised" groupings were chosen after seeing the results. The Limitations say so. The highlights and cover letter should not read as if they were confirmatory.

## Reproducibility
- Strengths: REPRODUCE.md gives an ordered pipeline, pinned `environment.yml`, a single `scripts/reproduce_all.sh`, a number audit (80 numbers, 0 unmatched for v23), and a figure pixel check (7/7 identical for v23). I ran the fprcal tests: 19 passed in 62 s.
- The only complete fresh-clone log (`logs/reproduce_all_2026-11-28.log`) covers v4-v7 only. It has no v8 (atlas-informed burn-in) or v9 (MHI-A) lines, and in that run Figure 2 was DIFFERENT and 10 v6 files differed. The second run log (`_run2`) stops after `analyse_v5.py` (8 lines). Please provide one complete fresh-clone log for the current script, including v8 and v9.
- Seed the `liblinear` fits in `run_v6b.py`/`run_v6c.py`. The cover letter says every figure "rebuilds pixel for pixel". That holds from committed inputs, not from a fresh rerun of Figure 2D. Qualify the sentence.
- Housekeeping: `environment.yml` says "manuscript (v21)". REPRODUCE section 5 mixes figure folders v15/v16/v17/v21/v22 and omits the Figure S3 script. The SI tables file is `si_tables_v16.md` and is titled "S1-S25", while the manuscript cites S1-S27. Many superseded scripts (`make_figures_v4`...`v8`, six graphical-abstract scripts) make the repository hard to navigate. Add a short map of which script makes which submitted item, and archive the rest.
- The repository URL and DOI are placeholders. Acceptance must be conditional on a tagged release.

## Ethics and declarations
Public de-identified data are used, and region labels are taken from study metadata, not ethnicity. Good. The text says clearly that the effects are model properties, not evidence about East Asian microbiomes. Still missing: the statement that GMWI2/GMHI developers were contacted, the AI-use statement, competing interests, funding and author contributions. GMHI and MHI-A authors should also appear in the Acknowledgments next to GMWI2.

## MAJOR concerns
1. Readability for a broad audience: number density, daggers and length. Trim to one headline number per paragraph and move secondary analyses to the SI.
2. The novelty increment over SIAMCAT and known recalibration is under-sold. Reframe around the index audits, the tail-shape principle and a reportable portability interval.
3. Reproducibility record: no complete fresh-clone log covering v8/v9. Unseeded v6b/v6c fits. The cover-letter claim needs qualifying.

## MINOR concerns
- State the variance-decomposition shares in the main text.
- Explain the 41-149% CI. Reconcile 0.71 (Fig 2D) with 64% (Fig 2A) in the legend.
- Separate palettes for Figure 1A and 1B. Add a legend to S3B. Check the graphical-abstract version.
- Show sensitivity of the 70% figure to excluding AUROC < 0.6 and single-cohort tests.
- Version labels in environment.yml, REPRODUCE.md and the SI tables. Add an item-to-script map.
- Complete the declarations and the developer-contact statement.

## Scorecard (1-10; P75 in brackets)
| # | Dimension | Score | P75 |
|---|---|---|---|
| 1 | Biological/clinical significance | 8 | 8.0 |
| 2 | Scale and breadth | 8 | 8.0 |
| 3 | Novelty vs prior art | 6 | 7.0 |
| 4 | Rigor and statistics | 8 | 7.25 |
| 5 | External validation | 8 | 7.0 |
| 6 | Resource/tool value | 7 | 5.75 |
| 7 | Figures | 7 | 7.0 |
| 8 | Clarity and writing | 6 | 7.25 |
| 9 | Reproducibility | 8 | 7.25 |
| 10 | Actionable insight | 7 | 7.0 |
| | Total | 73 | 69.25 |

Below P75: novelty (3) and clarity (8).

**Score: 7/10. Decision: minor revision.**
