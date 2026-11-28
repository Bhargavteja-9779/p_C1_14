"""Plan v9 (protocol_v9.md): audit of MHI-A (Blount et al. 2022), a released index trained on data independent of
GMWI2/GMHI. Writes results/mhia_rows.csv.gz, mhia_perpop_{strict,full}.csv, mhia_results.json."""
import os, sys, json, numpy as np, pandas as pd
from scipy import stats
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, "..", "v4"))
from common_v4 import controls, healthy_studies, dropped_studies, STRICT_DROP_STUDIES, CACHE, META, MIN_N
OUT = os.path.join(H, "results"); os.makedirs(OUT, exist_ok=True)
ALPHA, CUT = 0.06, 7.2
NUM, DEN = ["c__Bacteroidia", "c__Clostridia"], ["c__Gammaproteobacteria", "c__Bacilli"]
EA = {"CHN", "JPN", "KOR"}
f = os.path.join(OUT, "mhia_results.json"); assert not os.path.exists(f), "already run"
rows, missing = [], 0
for s in healthy_studies():
    p = os.path.join(CACHE, "ra", f"{s}.csv")
    if s in dropped_studies() or not os.path.exists(p): continue
    X, md = controls(s)
    raw = pd.read_csv(p, index_col=0); raw.index = [i.split("|")[-1] for i in raw.index]; raw = raw.groupby(level=0).sum()[list(X.index)]
    for c in NUM + DEN:
        if c not in raw.index: missing += 1; raw.loc[c] = 0.0
    num, den = raw.loc[NUM].sum().values, raw.loc[DEN].sum().values
    with np.errstate(divide="ignore", invalid="ignore"): mhi = np.where(den > 0, num / np.where(den > 0, den, 1), np.where(num > 0, np.inf, 0.0))
    rows.append(pd.DataFrame(dict(study=s, sample_id=X.index, mhia=mhi, flag=(mhi <= CUT).astype(int), zero_den=(den == 0).astype(int), zero_both=((den == 0) & (num == 0)).astype(int),
                                  strict_person=md.strict_person.values, strict_study=s not in STRICT_DROP_STUDIES, country=META.loc[X.index, "country"].values,
                                  nonwest=(META.loc[X.index, "non_westernized"] == "yes").values)))
R = pd.concat(rows); R.to_csv(os.path.join(OUT, "mhia_rows.csv.gz"), index=False)
res = dict(Q1=dict(studies=int(R.study.nunique()), samples=int(len(R)), class_rows_absent_in_study_files=missing, passed=True),
           alpha=ALPHA, alpha_source="Blount 2022: 94% of PopCol healthy adults above 7.2", cut=CUT,
           zero_denominator=int(R.zero_den.sum()), zero_both=int(R.zero_both.sum()))
def dl(k, n):
    y = np.log((k + .5) / (n - k + .5)); v = 1 / (k + .5) + 1 / (n - k + .5); w = 1 / v; mu = (w * y).sum() / w.sum(); Q = (w * (y - mu) ** 2).sum(); df = len(y) - 1
    t2 = max(0, (Q - df) / (w.sum() - (w ** 2).sum() / w.sum())); ws = 1 / (v + t2); m2 = (ws * y).sum() / ws.sum(); se = ws.sum() ** -.5; t = stats.t.ppf(.975, len(y) - 2); ex = lambda x: 1 / (1 + np.exp(-x))
    return dict(pooled=ex(m2), tau=float(np.sqrt(t2)), I2=float(max(0, (Q - df) / Q)), Q_p=float(stats.chi2.sf(Q, df)), pi_lo=float(ex(m2 - t * np.sqrt(t2 + se ** 2))), pi_hi=float(ex(m2 + t * np.sqrt(t2 + se ** 2))))
gm = pd.read_csv(os.path.join(H, "..", "v6", "results", "gmwi2_perpop_strict.csv"))[["study", "fpr"]].rename(columns={"fpr": "fpr_gmwi2"})
for setname, D in [("strict", R[R.strict_person & R.strict_study]), ("full", R)]:
    P = D.groupby("study").agg(n=("flag", "size"), k=("flag", "sum"), country=("country", lambda x: x.mode().iloc[0]), nonwest=("nonwest", "mean"),
                               median_mhia=("mhia", "median")).reset_index()
    P["fpr"] = P.k / P.n; P = P[P.n >= MIN_N]; P["ea"] = P.country.isin(EA); P.to_csv(os.path.join(OUT, f"mhia_perpop_{setname}.csv"), index=False)
    o = dict(populations=int(len(P)), people=int(P.n.sum()), fpr_overall=float(P.k.sum() / P.n.sum()), fpr_range=[float(P.fpr.min()), float(P.fpr.max())], fpr_median=float(P.fpr.median()))
    o["H1"] = dl(P.k.values, P.n.values); o["H1"]["verdict"] = "supported" if o["H1"]["I2"] >= .5 else "falsified"
    lo, hi = ALPHA / 2, 1.5 * ALPHA; outm = (P.fpr < lo) | (P.fpr > hi)
    p_out = np.array([stats.binom.cdf(np.ceil(lo * n) - 1, n, ALPHA) + stats.binom.sf(np.floor(hi * n), n, ALPHA) for n in P.n])
    dp = np.zeros(len(p_out) + 1); dp[0] = 1
    for pi in p_out: dp[1:] = dp[1:] * (1 - pi) + dp[:-1] * pi; dp[0] *= (1 - pi)
    o["H2"] = dict(band=[lo, hi], out_observed=float(outm.mean()), out_count=int(outm.sum()), below=int((P.fpr < lo).sum()), above=int((P.fpr > hi).sum()),
                   out_expected=float(p_out.mean()), p=float(dp[int(outm.sum()):].sum()))
    e, oth = P[P.ea].fpr, P[~P.ea].fpr
    o["H3"] = dict(n_ea=int(len(e)), n_other=int(len(oth)), median_ea=float(e.median()) if len(e) else None, median_other=float(oth.median()),
                   p=float(stats.mannwhitneyu(e, oth, alternative="greater").pvalue) if len(e) >= 3 else None)
    o["H3"]["verdict"] = "inconclusive" if len(e) < 3 else ("supported" if o["H3"]["p"] < .05 else "not supported")
    nw = P.nonwest > .5
    o["secondary_nonwest"] = dict(n_nw=int(nw.sum()), median_nw=float(P[nw].fpr.median()) if nw.any() else None, median_west=float(P[~nw].fpr.median()),
                                  p_two_sided=float(stats.mannwhitneyu(P[nw].fpr, P[~nw].fpr).pvalue) if nw.sum() >= 3 else None)
    j = P.merge(gm, on="study")
    if setname == "strict" and len(j) >= 5: o["secondary_rho_gmwi2"] = dict(pops=int(len(j)), rho=float(stats.spearmanr(j.fpr, j.fpr_gmwi2)[0]), p=float(stats.spearmanr(j.fpr, j.fpr_gmwi2)[1]))
    res[setname] = o
ps = sorted([(h, res["strict"][h]["p"]) for h in ["H2", "H3"] if res["strict"][h].get("p") is not None], key=lambda z: z[1])
res["holm_strict"] = {h: float(min(1, max((len(ps) - j) * pj for j, (_, pj) in enumerate(ps[: i + 1])))) for i, (h, _) in enumerate(ps)}
json.dump(res, open(f, "w"), indent=1); print(json.dumps(res, indent=1))
