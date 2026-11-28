# Round 22 triage (blind panel on v23: statistics 7, novelty 7, editor 7; all minor; totals 69 / ~72 / 73)
## Novelty
- Poyet [12] credit: web check (bioRxiv full text, Methods verbatim) confirms they applied GMHI across industrialised and
  non-industrialised populations; results wording unverified -> credited for the application only, contribution
  restated (within-training-data pattern, size, causal test, index-specific failures). Authors to confirm against Cell.
- Reframed around three new findings (portability interval; index-specific mislabelling; tail principle); prior-shift
  assumption contradicted by the data stated; fprcal described as a small implementation.
## Statistics
- M1 stricter nulls: v5/posthoc_r22_null.py -> 25% expected with cut-off error (70% observed); centred 63% vs 18%;
  holds for AUROC >= 0.65 and >= 3 training cohorts. M2 subsets in text. M3 fold-model rho claim softened ("under none of
  our scorings did better classifiers transfer better"). M4 MHI-A East Asian: "no clear excess (P = 0.22, 8 populations)".
- Minors: raw vs Holm labels; 75% of splits worded as not the criterion; "in theory" 5%; highlight 41% post hoc;
  variance shares in text; GMHI gate "passed narrowly as planned".
## Editor
- GA summary cut to three claims; site heading changed; Fig 2D legend explains CI > 100% and 0.71 vs 0.64; Fig 1A own
  palette; S3B legend; acknowledgments add GMHI, MHI-A.
- Reproducibility: v6b/v6c seeded and regenerated (v6b < 0.5% change; v6c SI numbers updated); item-to-script map in
  REPRODUCE.md; environment.yml label; reproduce_all.sh updated; complete fresh-clone run launched.
- Not done: removing daggers wholesale (honesty labels kept), archiving old scripts (map added instead).
