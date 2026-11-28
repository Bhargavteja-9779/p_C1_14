"""POST HOC (review r22, statistics M1-M2): stricter chance comparisons for the headline out-of-band share.
(1) Null with cut-off estimation error: if every healthy population matched the training controls, each classifier's
true FPR at its cut-off would be p_c ~ Beta(n0 - k + 1, k) (k = ceil(0.9 n0), n0 = training controls), shared by all
its populations; expected share of pairs outside 0.05-0.15 integrates binomial noise over p_c.
(2) Centred: each classifier's band is centred on its own pooled FPR (0.5x to 1.5x the DerSimonian-Laird pooled FPR),
removing overall miscalibration; observed vs binomial expectation at the pooled FPR.
(3) Strata: AUROC >= 0.65; classifiers trained on >= 3 cohorts. Strict set, refit scoring."""
import os, json, numpy as np, pandas as pd
from scipy import stats
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(H, "results")
p = pd.read_csv(os.path.join(R, "v5_perpop_strict.csv")); het = pd.read_csv(os.path.join(R, "v5_het_strict.csv"))
ref = pd.read_csv(os.path.join(H, "..", "v8", "results", "v8_train_ref.csv")); T = pd.read_csv(os.path.join(R, "tests_v5.csv"))
p = p.merge(het[["test", "model", "pooled", "auroc"]], on=["test", "model"]).merge(ref[["test", "model", "n_controls"]], on=["test", "model"]).merge(T[["test", "model", "cohorts"]], on=["test", "model"])
grid = np.linspace(.0005, .9995, 2000)
def p_out_band(n, lo, hi, pv): return stats.binom.cdf(np.ceil(lo * n) - 1, n, pv) + stats.binom.sf(np.floor(hi * n), n, pv)
exp_cut = []
for _, r in p.iterrows():
    n0 = int(r.n_controls); k = int(np.ceil(.9 * n0)); w = stats.beta.pdf(grid, n0 - k + 1, k); w = w / w.sum()
    exp_cut.append(float((p_out_band(int(r.n), .05, .15, grid) * w).sum()))
p["exp_null_cut"] = exp_cut
p["out"] = (p.fpr < .05) | (p.fpr > .15)
p["out_c"] = (p.fpr < .5 * p.pooled) | (p.fpr > 1.5 * p.pooled)
p["exp_c"] = [float(p_out_band(int(n), .5 * q, 1.5 * q, q)) for n, q in zip(p.n, p.pooled)]
def summ(d): return dict(pairs=int(len(d)), observed_out=float(d.out.mean()), expected_null_with_cutoff_error=float(d.exp_null_cut.mean()),
                         observed_out_centred=float(d.out_c.mean()), expected_centred=float(d.exp_c.mean()))
out = dict(all=summ(p), auroc_ge_065=summ(p[p.auroc >= .65]), trained_on_ge3_cohorts=summ(p[p.cohorts >= 3]),
           auroc_ge_065_and_ge3_cohorts=summ(p[(p.auroc >= .65) & (p.cohorts >= 3)]),
           classifiers_ge3_cohorts=int(p[p.cohorts >= 3][["test", "model"]].drop_duplicates().shape[0]))
json.dump(out, open(os.path.join(R, "posthoc_r22_null.json"), "w"), indent=1); print(json.dumps(out, indent=1))
