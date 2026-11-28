"""Plan v8b (protocol_v8b.md): empirical-Bayes shrinkage of the local 90th-percentile shift (EBQ) vs the order-statistic burn-in (OS) with
few local people. Designs and populations are those of plan v5 H4 (analyse_v5.py). Writes results/v8b_units.csv, results/v8b_results.json
(reads results/v8_train_ref.csv from plan v8; refits are not repeated).
Columns keep the v8 names: EB = EBQ (shrunk local q90 shift), SHIFT = unshrunk local q90, PRIOR = PRIOR90 (t + mu)."""
import os, sys, json, zlib, numpy as np, pandas as pd, warnings; warnings.filterwarnings("ignore")
from multiprocessing import Pool
from scipy import stats
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, "..", "v5"))
from common_v5 import *
from src.pipeline import Pipeline
import atlas_v5 as A5
OUT = os.path.join(H, "results"); os.makedirs(OUT, exist_ok=True)
NS = (20, 50, 100)
def k_os(N): return int(np.ceil((N + 1) * (1 - A)))
def os_cut(b): k = k_os(len(b)); return np.inf if k > len(b) else np.sort(b)[k - 1]
def train_ref(a):
    name, model = a; case, studies = A5.TESTS[name]; X, y, g, M = A5.load_cc(case, studies)
    p = Pipeline(model).fit(X.values, y, g); s0 = p.oof[y == 0]
    return dict(test=name, model=model, t=float(np.quantile(s0, 1 - A)), m0=float(np.median(s0)), n_controls=int(len(s0)))
if __name__ == "__main__":
    f = os.path.join(OUT, "v8b_results.json"); assert not os.path.exists(f), "already run"
    ref = pd.read_csv(os.path.join(OUT, "v8_train_ref.csv"))
    r = pd.read_csv(os.path.join(OUT5, "atlas_rows_v5.csv.gz"))
    thr = r.groupby(["test", "model"]).thr.first().reset_index().merge(ref, on=["test", "model"])
    assert np.allclose(thr.thr, thr.t, atol=1e-12), "training cut-off does not reproduce the atlas"
    res = []
    for (t, m), g in r.groupby(["test", "model"]):
        rr = ref[(ref.test == t) & (ref.model == m)].iloc[0]; t0, m0 = rr.t, rr.m0
        sz = g.groupby("study").size(); keep = sz[sz >= MIN_N].index
        d90 = pd.Series({q: float(np.quantile(g[g.study == q].score.values, 1 - A)) - t0 for q in keep})
        vN = {}
        for N in NS:
            vals = {}
            for q in keep:
                sv = g[g.study == q].score.values
                if len(sv) < 2 * N: continue  # only populations large enough to subsample N
                rq = np.random.default_rng(zlib.crc32(f"{t}{m}{q}{N}".encode())); q0 = np.quantile(sv, 1 - A)
                vals[q] = float(np.var([np.quantile(rq.choice(sv, min(N, len(sv)), replace=False), 1 - A) - q0 for _ in range(200)]))
            vN[N] = pd.Series(vals)
        def rules(b, s):
            o = d90.drop(s, errors="ignore"); mu, s2 = float(o.mean()), float(o.var(ddof=1)); v = float(vN[len(b)].drop(s, errors="ignore").mean())
            d = float(np.quantile(b, 1 - A)) - t0; w = s2 / (s2 + v)
            return dict(OS=os_cut(b), SHIFT=t0 + d, EB=t0 + mu + w * (d - mu), PRIOR=t0 + mu, w=w)
        for s, x in g.groupby("study"):
            if len(x) < 120: continue
            md = META.loc[x.sample_id]; sc = x.score.values
            order = np.argsort(md.NCBI_accession.astype(str).values + "|" + md.index.values.astype(str), kind="stable")
            xs = sc[order]; ev = xs[100:]
            for N in NS:
                c = rules(xs[:N], s); e = {k: abs(np.mean(ev >= c[k]) - A) for k in ["OS", "SHIFT", "EB", "PRIOR"]}
                tl = {k + "_tail": float(np.mean(ev >= c[k]) > .15) for k in ["OS", "SHIFT", "EB", "PRIOR"]}
                res.append(dict(test=t, model=m, design="accession", pop=s, N=N, w=c["w"], **e, **tl))
            rng = np.random.default_rng(zlib.crc32(f"{t}{m}{s}".encode()))
            for cov in ["age", "BMI"]:
                v = pd.to_numeric(md[cov], errors="coerce").values
                if np.isfinite(v).mean() < .8: continue
                ok = np.isfinite(v); lo, hi = ok & (v <= np.median(v[ok])), ok & (v > np.median(v[ok]))
                if lo.sum() < 100 or hi.sum() < 40: continue
                L, Hs = sc[lo], sc[hi]
                perms = [rng.permutation(lo.sum()) for _ in range(200)]
                for N in NS:
                    acc = {k: [] for k in ["OS", "SHIFT", "EB", "PRIOR"]}; tail = {k: [] for k in acc}; ws = []
                    for pm in perms:
                        c = rules(L[pm[:N]], s); ws.append(c["w"])
                        for k in acc: fpr = np.mean(Hs >= c[k]); acc[k].append(abs(fpr - A)); tail[k].append(fpr > .15)
                    res.append(dict(test=t, model=m, design=f"cov_{cov}", pop=s, N=N, w=float(np.mean(ws)), **{k: float(np.mean(acc[k])) for k in acc},
                                    **{k + "_tail": float(np.mean(tail[k])) for k in acc}))
    U = pd.DataFrame(res); U.to_csv(os.path.join(OUT, "v8b_units.csv"), index=False)
    pt = U.groupby(["test", "model", "N"])[["OS", "SHIFT", "EB", "PRIOR"]].mean().reset_index()
    def wide(N): return pt[pt.N == N].set_index(["test", "model"])
    o20, o100 = wide(20), wide(100)
    out = dict(units=int(len(U) / len(NS)), populations=int(U["pop"].nunique()), classifiers=int(len(o20)))
    out["mean_error"] = {f"{k}_N{N}": float(wide(N)[k].mean()) for N in NS for k in ["OS", "SHIFT", "EB", "PRIOR"]}
    out["tail_share"] = {f"{k}_N{N}": float(U[U.N == N][k + "_tail"].mean()) for N in NS for k in ["OS", "SHIFT", "EB", "PRIOR"]}
    out["mean_w_N20"] = float(U[U.N == 20].w.mean())
    # population-clustered bootstrap (pooled over classifiers): unit errors averaged per classifier within each resample
    pops = U["pop"].unique(); rng = np.random.default_rng(100); rel, d2 = [], []
    U20, U100 = U[U.N == 20], U[U.N == 100]
    for _ in range(2000):
        pick = rng.choice(pops, len(pops), replace=True); cnt = pd.Series(pick).value_counts()
        def agg(D, col):
            D = D[D["pop"].isin(cnt.index)]; wgt = D["pop"].map(cnt)
            return (D[col] * wgt).groupby([D.test, D.model]).sum() / wgt.groupby([D.test, D.model]).sum()
        eb20, os20, os100 = agg(U20, "EB").mean(), agg(U20, "OS").mean(), agg(U100, "OS").mean()
        rel.append(1 - eb20 / os20); d2.append(eb20 - os100)
    better = int((o20.EB < o20.OS).sum())
    out["H1"] = dict(classifiers_EB_better=better, rel_reduction=float(1 - o20.EB.mean() / o20.OS.mean()), ci95=[float(np.percentile(rel, 2.5)), float(np.percentile(rel, 97.5))],
                     wilcoxon_p=float(stats.wilcoxon(o20.EB - o20.OS).pvalue))
    out["H1"]["verdict"] = ("supported" if better >= 21 and out["H1"]["ci95"][0] > 0 else "falsified" if better <= 14 or out["H1"]["rel_reduction"] <= 0 else "inconclusive")
    diff = float(o20.EB.mean() - o100.OS.mean())
    out["H2"] = dict(diff_EB20_minus_OS100=diff, ci95=[float(np.percentile(d2, 2.5)), float(np.percentile(d2, 97.5))], p_one_sided=float(np.mean(np.array(d2) >= .01)))
    out["H2"]["verdict"] = "supported" if out["H2"]["ci95"][1] < .01 else "not supported"
    ps = sorted([("H1", out["H1"]["wilcoxon_p"]), ("H2", max(out["H2"]["p_one_sided"], 1 / 2000))], key=lambda z: z[1])
    out["holm"] = {h: float(min(1, max((len(ps) - j) * pj for j, (_, pj) in enumerate(ps[: i + 1])))) for i, (h, _) in enumerate(ps)}
    # secondary: strict set populations only
    S = r[(r.strict_person == True) & ~r.study.isin(STRICT_DROP_STUDIES)].study.unique()
    out["secondary_strict_pops"] = {f"{k}_N20": float(U20[U20["pop"].isin(S)].groupby(["test", "model"])[k].mean().mean()) for k in ["OS", "SHIFT", "EB", "PRIOR"]}
    out["secondary_classifiers_EB_better_than_SHIFT_N20"] = int((o20.EB < o20.SHIFT).sum())
    out["secondary_classifiers_EB_better_than_PRIOR_N20"] = int((o20.EB < o20.PRIOR).sum())
    out["check_OS_N100_equals_H4"] = out["mean_error"]["OS_N100"]  # must equal v5_summary H4 mean_burn (0.0382)
    json.dump(out, open(f, "w"), indent=1); print(json.dumps(out, indent=1))
