"""Read the q4 results and rebuild paths A and B with research code."""
import json
import os
import sys
from pathlib import Path

import numpy as np

ROOT = os.environ.get("AIPORT_ROOT")
if not ROOT:
    print("Without the research code, read "
          "ch21/out/ch21_check.txt")
    sys.exit(2)
ROOT = Path(ROOT)
sys.path.insert(0, str(ROOT / "book_latam" / "experiments"))
import latam as L  # noqa: E402
import engine as E  # noqa: E402
import mortality as M  # noqa: E402
import q4_binational as Q  # noqa: E402

f = ROOT / "book_latam" / "results" / "us_mx" / "q4" / "results.json"
d = json.loads(f.read_text(encoding="utf-8"))
print("sample", d["sample"]["from"], d["sample"]["to"],
      d["sample"]["months"], "months")
for name, cell in d["cells"].items():
    for k, m in cell["metrics"].items():
        print(f"{name} {k}: CE {m['ce']:.3f} p_min {m['p_min']:.3f}"
              f" income p50 {m['withdraw_real']['p50']:.3f}")
df = Q.rows_joint()
Y = E.MAX_AGE - Q.AGE0 + 1
P = Q.draw_joint(df, Y, L.SEEDS["us_mx"])
# Mexican table in place of the SSA table (only C's payments change)
S = E.survival(M.base_table("mx")["q"]["u"], Q.AGE0)
sim = Q.simulate(P, S, 2.0, d["r_tech_mx"])
for k in "AB":
    med = np.median(sim[k], axis=0)
    low = [62 + i for i in range(34) if med[i] < 0.5]
    span = f"ages {low[0]}-{low[-1]}" if low else "none"
    print(f"{k} median: age62 {med[0]:.3f} age68 {med[6]:.3f}"
          f" age75 {med[13]:.3f} below0.5 {span}")
for bal in (2.0, 5.0):
    b = Q.simulate(P, S, bal, d["r_tech_mx"])["B"]
    short = np.mean((b[:, :8] < 0.5).any(axis=1))
    print(f"balance {bal:.0f} B: paths below 0.5 at 62-69: {short:.1%}")
