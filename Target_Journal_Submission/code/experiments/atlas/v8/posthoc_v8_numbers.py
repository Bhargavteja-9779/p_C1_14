"""POST HOC (summary numbers of plans v8/v8b for the text): order-statistic burn-in error at N = 20, 50, 100 relative to
the training cut-off (v5 H4 units, same designs), and the tail-shift diagnosis."""
import os, json
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(H, "results")
s = json.load(open(os.path.join(H, "..", "v5", "results", "v5_summary.json")))["H4"]; v8 = json.load(open(os.path.join(R, "v8_results.json")))
src = s["mean_src"]; out = dict(training_cut_error=src, **{f"OS_N{N}_error": v8["mean_error"][f"OS_N{N}"] for N in (20, 50, 100)},
                                **{f"OS_N{N}_rel_reduction": 1 - v8["mean_error"][f"OS_N{N}"] / src for N in (20, 50, 100)})
json.dump(out, open(os.path.join(R, "posthoc_v8_numbers.json"), "w"), indent=1); print(out)
