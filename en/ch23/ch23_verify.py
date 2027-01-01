# Rebuild 8 main intervals and Holm p from the stored 20 batches
import json
import math
import os
import statistics
import sys
from pathlib import Path

root = os.environ.get("AIPORT_ROOT")
if not root:
    print("Without the research code, read "
          "ch23/out/ch23_verify.txt")
    sys.exit(2)
RES = Path(root) / "book_latam" / "results"
T95 = 2.0930240544082634                    # t(19) 97.5%


def load(*p):
    return json.loads(RES.joinpath(*p).read_text(encoding="utf-8"))


agg = load("v2", "p4_aggregate.json")


def interval(a, b):
    d = [x - y for x, y in zip(a["batches"], b["batches"])]
    m = statistics.mean(d)
    h = T95 * statistics.stdev(d) / math.sqrt(len(d))
    return m - h, m + h


worst = 0.0
for c in ("cl", "mx", "pe", "co"):
    for sample in ("local", "usd"):
        cell = load("p4", "jobs", f"{c}_{sample}_base_nat.json")["cells"]["base"]
        rules = cell["rules"]
        for kind in ("matched", "4pct"):
            w0 = cell["rv_payout"] if kind == "matched" else 0.04
            lo, hi = interval(rules["RV"], rules[f"W4a@{w0:.5f}"])
            key = f"{c}:RV-W4a:{kind}"
            saved = agg["main_family"][key][sample]["ci95"]
            worst = max(worst, abs(lo - saved[0]), abs(hi - saved[1]))
            if sample == "local":
                print(f"{key:18s} {lo * 100:5.2f}~{hi * 100:5.2f}%p")
print(f"largest gap from the stored intervals {worst:.1e}")

ps = sorted((v["p_worse_sample"], k) for k, v in agg["main_family"].items())
run = 0.0
for i, (p, k) in enumerate(ps):
    run = max(run, min(1.0, (len(ps) - i) * p))
    gap = abs(run - agg["main_family"][k]["p_holm"])
    assert gap <= 1e-12 * run + 1e-300
print(f"largest Holm-adjusted p {run:.1e} (all 8 match stored)")
print("rerun flags (within 2 std errors of 0):",
      len(agg["monte_carlo_rerun_flags"]))

dm = load("p4", "jobs", "cl_local_dm_nat.json")
dp = load("p4", "jobs", "cl_local_dp_nat.json")
names = [p.name for p in (RES / "p4" / "jobs").glob("cl_local_d*_nat.json")]
print("dividend cell files:", ", ".join(sorted(names)))
for tag, j in (("d-1.5", dm), ("d+1.5", dp)):
    cell = j["cells"]["base"]
    lo, hi = interval(cell["rules"]["RV"], cell["rules"]["W4a@0.04000"])
    print(f"Chile {tag} RV-W4a(4%) {lo * 100:.2f}~{hi * 100:.2f}%p")
