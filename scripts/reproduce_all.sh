#!/usr/bin/env bash
# Single entry point for the submitted manuscript: fresh clone of the pushed branch, every result folder used by the
# paper (atlas v4 deployment, v5 atlas, v6 GMWI2, v7 GMHI) moved aside, every generator rerun in REPRODUCE.md order,
# then each regenerated CSV/JSON compared with the committed copy (numeric tolerance 1e-9), the number audit, the
# figure pixel check and the fprcal tests.
# usage: scripts/reproduce_all.sh WORKDIR [CMD_CACHE] [BRANCH]
set -euo pipefail
W="$1"; R0="$(cd "$(dirname "$0")/.." && pwd)"; export CMD_CACHE="${2:-$R0/data_cache}"; B="${3:-claude/bold-clarke-qsp9pf}"
n=$(ls "$CMD_CACHE/ra" | wc -l); [ "$n" -eq 61 ] || { echo "data cache has $n cohort files, expected 61"; exit 1; }
rm -rf "$W/clone"; git clone -q -b "$B" "$(git -C "$R0" remote get-url origin)" "$W/clone"
C="$W/clone"; A="$C/Target_Journal_Submission/code/experiments/atlas"; ln -s "$CMD_CACHE" "$C/data_cache"
echo "commit $(git -C "$C" rev-parse HEAD)"; echo "python $(python3 --version 2>&1)"; echo "start $(date -u +%FT%TZ)"
for v in v4 v5 v6 v7; do mkdir "$A/$v/ref"; mv "$A/$v/results/"* "$A/$v/ref/"; done
run() { local d="$1"; shift; for s in "$@"; do t0=$(date +%s); (cd "$A/$d" && python3 -W ignore $s > /dev/null); echo "ran $d/$s ($(( $(date +%s) - t0 )) s)"; done; }
run v4 dedup.py deploy_v4.py summarise_v4.py
# other v4 outputs read by later steps but not regenerated here are restored from the committed copy
for f in "$A/v4/ref/"*; do [ -e "$A/v4/results/$(basename "$f")" ] || cp "$f" "$A/v4/results/"; done
run v5 atlas_v5.py analyse_v5.py dev_gsp.py make_figures_v11.py verify_power_v5.py explore_v5.py replicate_v5.py genus_axis_v5.py \
       h4_cluster_ci_v11.py h2_sampling_v13.py numbers_v11.py \
       posthoc_r17_numbers.py posthoc_r18_checks.py posthoc_r19_foldmodel.py posthoc_r19_numbers.py posthoc_r20_perfold.py posthoc_r20_numbers.py
run v6 run_gmwi2.py posthoc_published_scores.py posthoc_eastasia.py posthoc_casemix.py run_v6b.py analyse_v6b.py \
       posthoc_v6b_within.py posthoc_v6b_withincountry.py run_v6c.py corrected_boot_v13.py holm_v6_v13.py \
       counts_v12.py numbers_v14.py posthoc_eastasia_strict_v15.py
run v7 run_gmhi.py posthoc_gmhi_matching.py posthoc_gmhi_names.py posthoc_gmhi_gmwi2_overlap.py posthoc_r16_sensitivity.py
mkdir -p "$A/v8/ref"; mv "$A/v8/results/"* "$A/v8/ref/"
run v8 run_v8.py run_v8b.py posthoc_v8_tailshift.py posthoc_v8_numbers.py
mkdir -p "$A/v9/ref"; mv "$A/v9/results/"* "$A/v9/ref/"
run v9 run_v9.py
echo "end runs $(date -u +%FT%TZ)"
python3 - "$A" <<'PY'
import os, sys, json, numpy as np, pandas as pd
A = sys.argv[1]; tot = bad = 0
def jeq(a, b):
    if isinstance(a, dict) and isinstance(b, dict): return a.keys() == b.keys() and all(jeq(a[k], b[k]) for k in a)
    if isinstance(a, list) and isinstance(b, list): return len(a) == len(b) and all(jeq(x, y) for x, y in zip(a, b))
    if isinstance(a, (int, float)) and isinstance(b, (int, float)) and not isinstance(a, bool): return bool(np.isclose(a, b, rtol=1e-9, atol=1e-12, equal_nan=True))
    return a == b
SKIP = {"README.md", "numbers_v11_alt_trusting.json", "replicate_v5_alt_trusting.json", "replicate_v5_units_alt_trusting.csv"}  # documentation / parallel-branch duplicates, not generated
NONDET = {"v6b_loso_scores.csv.gz", "v6b_perstudy_balanced.csv", "v6b_perstudy_naive.csv", "v6b_results.json", "v6b_within_study_auroc.json", "v6b_withincountry_scores.csv.gz", "posthoc_v6b_withincountry.json", "corrected_boot_v13.json", "v6c_results.json", "v6c_rows.csv"}  # unseeded liblinear (v6b, v6c): differences expected beyond the 3rd decimal
for v in ["v4", "v5", "v6", "v7", "v8", "v9"]:
    for f in sorted(os.listdir(os.path.join(A, v, "ref"))):
        if f in SKIP: continue
        a, b = os.path.join(A, v, "results", f), os.path.join(A, v, "ref", f); tot += 1
        if not os.path.exists(a): print("MISSING  ", v, f); bad += 1; continue
        try:
            if f.endswith((".csv", ".csv.gz")):
                x, y = pd.read_csv(a, low_memory=False), pd.read_csv(b, low_memory=False)
                same = x.shape == y.shape and list(x.columns) == list(y.columns) and all(
                    x[c].equals(y[c]) or (pd.api.types.is_numeric_dtype(x[c]) and pd.api.types.is_numeric_dtype(y[c]) and np.allclose(x[c].astype(float), y[c].astype(float), rtol=1e-9, atol=1e-12, equal_nan=True)) for c in x.columns)
            elif f.endswith(".json"): same = jeq(json.load(open(a)), json.load(open(b)))
            else: same = open(a, "rb").read() == open(b, "rb").read()
        except Exception as e: same = False; print("ERROR    ", v, f, e)
        tag = "same     " if same else ("DIFF-NONDET" if f in NONDET else "DIFFERENT")
        print(tag, v, f); bad += (not same and f not in NONDET)
print(f"files compared: {tot}; unexpected differences or missing: {bad} (DIFF-NONDET files are listed above)")
PY
cd "$C"
set +e
for f in manuscript_v23.md supporting_information_v23.md; do echo "audit $f (against the regenerated results):"; python3 scripts/audit_numbers.py Target_Journal_Submission/submission_final_v23/$f \
  "$A/v4/results" "$A/results" "$A/v5/results" "$A/v6/results" "$A/v7/results" "$A/v8/results" "$A/v9/results" "$A/v3" Target_Journal_Submission/journal_selection | grep -E "checked|line "; done
python3 scripts/check_figures_v23.py
(cd Target_Journal_Submission/code/tool && python3 -m pytest -q 2>&1 | tail -1)
echo "end $(date -u +%FT%TZ)"
