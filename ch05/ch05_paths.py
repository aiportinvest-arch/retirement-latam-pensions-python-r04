"""5장 (b) 연구 엔진으로 칠레 기준 칸을 다시 계산해 저장값과 맞춘다."""
import json
import os
import sys
from pathlib import Path

import numpy as np

root = os.environ.get("AIPORT_ROOT")
if not root:
    print("연구 코드가 없으면 ch05/out/ 출력을 읽는다")
    sys.exit(2)
B = Path(root) / "book_latam"
sys.path.insert(0, str(B / "experiments"))
import latam as L            # noqa: E402
import engine as E           # noqa: E402
import mortality as M        # noqa: E402
import q1_rp_rv as Q         # noqa: E402

saved = json.loads((B / "results" / "cl" / "q1" / "results.json")
                   .read_text(encoding="utf-8"))["cells"]["base_local"]
rows = L.build_sample("cl")
seed = L.SEEDS["cl"]
g, p = Q.growth(rows, seed, 65, L.POST_EQUITY["cl"])
g2, _ = Q.growth(rows, seed, 65, L.POST_EQUITY["cl"])
g3, _ = Q.growth(rows, seed + 1, 65, L.POST_EQUITY["cl"])
print("경로·해 수", g.shape, "| 같은 시드 동일:", np.array_equal(g, g2),
      "| 다른 시드 동일:", np.array_equal(g, g3))
tab = M.base_table("cl")
q = tab["q"]["u"]
out = Q.run_cell(g, E.survival(q, 65), M.scaled(q, 1.0), 65,
                 Q.r_real_base("cl"), 0.05)
for k, m in out["rules"].items():
    s = saved["rules"][k]
    print(f"{k:<4}CE {m['ce']:.5f} 저장 {s['ce']:.5f} "
          f"p_min {m['p_min']:.3f}")
for k, v in out["vs_RP"].items():
    lo, hi = v["ci95"]
    gap = max(abs(np.subtract(v["ci95"], saved["vs_RP"][k]["ci95"])))
    print(f"{k} - RP {v['diff']:+.5f} [{lo:+.5f}, {hi:+.5f}] "
          f"{v['verdict']} 저장과 차이 {gap:.0e}")
