"""POST HOC diagnosis of plan v8 H1 (falsified): does a population shift the upper tail of the healthy score
distribution differently from its centre? For each classifier x full-set population (n >= 20): d50 = median(pop) - m0,
d90 = q90(pop) - t (m0, t: median and 90th percentile of training out-of-fold control scores). Reports how well d50
predicts d90, the FPR error of shifting the cut-off by d50 (location model, all people), and the scale ratio
(IQR of population / IQR of training controls is not available without the controls, so we use q90 - median)."""
import os, sys, json, numpy as np, pandas as pd
from scipy import stats
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, "..", "v5"))
from common_v5 import OUT5, MIN_N, A
ref = pd.read_csv(os.path.join(H, "results", "v8_train_ref.csv")); r = pd.read_csv(os.path.join(OUT5, "atlas_rows_v5.csv.gz"))
rows = []
for (t, m), g in r.groupby(["test", "model"]):
    rr = ref[(ref.test == t) & (ref.model == m)].iloc[0]
    for s, x in g.groupby("study"):
        if len(x) < MIN_N: continue
        sc = x.score.values; d50 = np.median(sc) - rr.m0; d90 = np.quantile(sc, 1 - A) - rr.t
        rows.append(dict(test=t, model=m, study=s, n=len(sc), d50=d50, d90=d90, spread_pop=np.quantile(sc, .9) - np.median(sc), spread_train=rr.t - rr.m0,
                         fpr_train_cut=np.mean(sc >= rr.t), fpr_loc_cut=np.mean(sc >= rr.t + d50)))
D = pd.DataFrame(rows); D.to_csv(os.path.join(H, "results", "posthoc_v8_tailshift.csv"), index=False)
out = dict(pairs=int(len(D)), spearman_d50_d90=float(stats.spearmanr(D.d50, D.d90)[0]),
           r2_d90_on_d50_within_classifier=float(np.mean([np.corrcoef(g.d50, g.d90)[0, 1] ** 2 for _, g in D.groupby(["test", "model"]) if len(g) > 3])),
           median_ratio_spread_pop_over_train=float((D.spread_pop / D.spread_train).median()),
           share_spread_ratio_outside_08_125=float((((D.spread_pop / D.spread_train) < .8) | ((D.spread_pop / D.spread_train) > 1.25)).mean()),
           mean_abs_err_training_cut=float((D.fpr_train_cut - A).abs().mean()), mean_abs_err_location_cut_all_people=float((D.fpr_loc_cut - A).abs().mean()))
json.dump(out, open(os.path.join(H, "results", "posthoc_v8_tailshift.json"), "w"), indent=1); print(out)
