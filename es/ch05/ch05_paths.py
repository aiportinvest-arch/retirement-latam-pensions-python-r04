"""Cap. 5 (b) Recalcula la celda base de Chile con el motor de
investigación y la compara con lo guardado."""
import json
import os
import sys
from pathlib import Path

import numpy as np

root = os.environ.get("AIPORT_ROOT")
if not root:
    print("Sin el código de investigación, lea ch05/out/ch05_paths.txt")
    sys.exit(2)
B = Path(root) / "book_latam"
sys.path.insert(0, str(B / "experiments"))
import latam as L            # noqa: E402
import engine as E           # noqa: E402
import mortality as M        # noqa: E402
import q1_rp_rv as Q         # noqa: E402

WORD = {"better": "mejor", "worse": "peor",
        "not distinguishable": "no se distingue"}
saved = json.loads((B / "results" / "cl" / "q1" / "results.json")
                   .read_text(encoding="utf-8"))["cells"]["base_local"]
rows = L.build_sample("cl")
seed = L.SEEDS["cl"]
g, p = Q.growth(rows, seed, 65, L.POST_EQUITY["cl"])
g2, _ = Q.growth(rows, seed, 65, L.POST_EQUITY["cl"])
g3, _ = Q.growth(rows, seed + 1, 65, L.POST_EQUITY["cl"])
print("trayectorias y años", g.shape)
print("misma semilla, igual:", np.array_equal(g, g2),
      "| otra semilla, igual:", np.array_equal(g, g3))
tab = M.base_table("cl")
q = tab["q"]["u"]
out = Q.run_cell(g, E.survival(q, 65), M.scaled(q, 1.0), 65,
                 Q.r_real_base("cl"), 0.05)
for k, m in out["rules"].items():
    s = saved["rules"][k]
    print(f"{k:<4}CE {m['ce']:.5f} guardado {s['ce']:.5f} "
          f"p_min {m['p_min']:.3f}")
for k, v in out["vs_RP"].items():
    lo, hi = v["ci95"]
    gap = max(abs(np.subtract(v["ci95"], saved["vs_RP"][k]["ci95"])))
    print(f"{k} - RP {v['diff']:+.5f} [{lo:+.5f}, {hi:+.5f}] "
          f"{WORD.get(v['verdict'], v['verdict'])} dif. {gap:.0e}")
