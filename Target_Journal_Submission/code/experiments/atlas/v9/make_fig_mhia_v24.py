"""Figure S3 (v24: colour legend in panel B, review r22): audit of a third released index with independent training data, MHI-A (plan v9). A: share of healthy
people flagged per strict population with exact 95% intervals and the pre-specified band; B: share flagged by MHI-A
against GMWI2 in the same 36 populations."""
import os, json, numpy as np, pandas as pd, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from scipy import stats
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(H, "results"); O = os.path.join(H, "..", "..", "..", "..", "manuscript", "figures_v24"); os.makedirs(O, exist_ok=True)
TXT, MUT, GRID, BLUE, ORA, DARK = "#0b0b0b", "#52514e", "#c3c2b7", "#2a78d6", "#eb6834", "#3d3a35"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 7, "axes.edgecolor": MUT, "xtick.color": MUT, "ytick.color": MUT, "axes.spines.top": False, "axes.spines.right": False, "axes.linewidth": .6})
res = json.load(open(os.path.join(R, "mhia_results.json"))); a0 = res["alpha"]
P = pd.read_csv(os.path.join(R, "mhia_perpop_strict.csv")).sort_values("fpr").reset_index(drop=True); x = np.arange(len(P))
col = np.where(P.ea, ORA, np.where(P.nonwest > .5, DARK, BLUE))
lo = [stats.beta.ppf(.025, k, n - k + 1) if k > 0 else 0 for k, n in zip(P.k, P.n)]; hi = [stats.beta.ppf(.975, k + 1, n - k) if k < n else 1 for k, n in zip(P.k, P.n)]
fig, ax = plt.subplots(1, 2, figsize=(6.4, 2.9), gridspec_kw=dict(width_ratios=[1.3, 1])); plt.subplots_adjust(wspace=.35)
a = ax[0]; a.axhspan(a0 / 2, 1.5 * a0, color="#e4e3df", lw=0, zorder=0); a.vlines(x, lo, hi, color=GRID, lw=.7); a.scatter(x, P.fpr, s=12, c=col, zorder=3)
a.axhline(a0, color=TXT, lw=.7, ls="--"); a.text(.5, a0 * 1.5 + .015, "pre-specified band", color=MUT, fontsize=6)
for i in [len(P) - 1, len(P) - 2]: a.text(x[i] - .6, P.fpr[i], f"{P.country[i]}", ha="right", va="center", fontsize=5.5, color=MUT)
a.set_xticks([]); a.set_xlabel(f"{len(P)} strict healthy populations ({int(P.n.sum()):,} people)"); a.set_ylabel("healthy people flagged (MHI-A ≤ 7.2)")
a.set_title("A  MHI-A in healthy populations", loc="left", color=TXT)
from matplotlib.lines import Line2D
a.legend(handles=[Line2D([], [], marker="o", ls="", color=c, label=l) for c, l in [(BLUE, "other"), (ORA, "East Asian"), (DARK, "non-westernised")]], frameon=False, fontsize=6, loc="upper left")
gm = pd.read_csv(os.path.join(H, "..", "v6", "results", "gmwi2_perpop_strict.csv"))[["study", "fpr"]].rename(columns={"fpr": "g"}); j = P.merge(gm, on="study")
b = ax[1]; cj = np.where(j.ea, ORA, np.where(j.nonwest > .5, DARK, BLUE)); b.scatter(j.g, j.fpr, s=12, c=cj)
r = res["strict"]["secondary_rho_gmwi2"]; b.text(.98, .98, f"Spearman ρ = {r['rho']:.2f}", transform=b.transAxes, ha="right", va="top", fontsize=6, color=MUT)
b.legend(handles=[Line2D([], [], marker="o", ls="", color=c, label=l) for c, l in [(BLUE, "other"), (ORA, "East Asian"), (DARK, "non-westernised")]], frameon=False, fontsize=6, loc="center right"); b.set_xlabel("flagged by GMWI2"); b.set_ylabel("flagged by MHI-A"); b.set_title("B  Different indices, different populations", loc="left", color=TXT)
for e in ["png", "pdf"]: fig.savefig(os.path.join(O, f"figureS3_mhia.{e}"), dpi=300, bbox_inches="tight", facecolor="white")
print("ok")
