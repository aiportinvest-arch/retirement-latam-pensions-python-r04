# Recompute Mexico's withdrawal stress cells with the research code
import json
import os
import sys
from pathlib import Path

root = os.environ.get("AIPORT_ROOT")
if not root:
    print("Without the research code, read "
          "ch22/out/ch22_repro.txt")
    sys.exit(2)
exp = Path(root) / "book_latam" / "experiments"
sys.path.insert(0, str(exp))

import numpy as np                     # noqa: E402
import latam as L                      # noqa: E402  (before engine)
import engine as E                     # noqa: E402
import q5_stress as Q5                 # noqa: E402

saved = json.loads((exp.parent / "results" / "q5" / "results.json")
                   .read_text(encoding="utf-8"))["q1"]["mx"]
now = Q5.q1_stress("mx")               # this function writes no file
worst = 0.0
for tag in ("inflation", "fx"):
    for k in ("RV", "MIX", "W2"):
        a, b = now[tag][k], saved[tag][k]
        gap = max(abs(x - y) for x, y in zip(a["ci95"], b["ci95"]))
        worst = max(worst, gap)
        lo, hi = a["ci95"]
        print(f"{tag:9s} {k:3s} {lo:+.4f}~{hi:+.4f} {a['verdict']}")
print(f"largest gap from the stored intervals {worst:.1e}")

# Which paths are in the subsets: prices and peso, first 10 years
rows = L.build_sample("mx")
Y = E.MAX_AGE - 65 + 1
p, fx, _ = L.make_paths_x(rows, 10000, E.PRE_YEARS + Y, L.SEEDS["mx"])
a, b = E.PRE_YEARS, E.PRE_YEARS + 10
for name, x in (("cumulative prices", p.cpi_gross), ("pesos per dollar", fx)):
    c = np.prod(x[:, a:b], axis=1)
    q = np.percentile(c, [50, 90, 100])
    print(f"{name} (10y): median {q[0]:.2f} p90 {q[1]:.2f} "
          f"max {q[2]:.2f}")
