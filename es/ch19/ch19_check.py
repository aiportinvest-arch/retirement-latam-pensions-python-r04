"""Lee pq3.json y recalcula un caso con run() de la investigación."""
import json
import os
import sys
from pathlib import Path

import numpy as np

ROOT = os.environ.get("AIPORT_ROOT")
if not ROOT:
    print("Sin el código de investigación: lea ch19/out/ch19_check.txt")
    sys.exit(2)
ROOT = Path(ROOT)
sys.path.insert(0, str(ROOT / "book_latam" / "experiments"))
import latam as L  # noqa: E402,F401
import engine as E  # noqa: E402
import samples_v2 as SV  # noqa: E402
import v2_pq3 as P  # noqa: E402

f = ROOT / "book_latam" / "results" / "v2" / "pe" / "pq3.json"
d = json.loads(f.read_text(encoding="utf-8"))
print("Saldo a los 65 sin retiros:", f"{d['B65_p50_none']:.2f}")
print("caso                  saldo      dif. CE  por 1%")
for age in (30, 40, 50):
    for fr in (0.10, 0.50):
        k = f"one_off_a{age}_f{fr:.2f}"
        x = d["cases"][k]
        ch = x["B65_p50_change"]
        print(f"{k:<21}{ch:+8.1%}  {x['ce_diff']:+7.3f}"
              f"  {ch / fr:+.3f}")
mort = P.M.base_table("pe")
S = E.survival(mort["q"]["u"], 65)
rows = SV.build_sample_v2("pe")
r0, seed = SV.r_real_sealed("pe"), SV.SEEDS["pe"]
a = P.run(rows, seed, S, r0, P.N, {})
b = P.run(rows, seed, S, r0, P.N, {40: 0.25})
got = np.median(b["B65"]) / np.median(a["B65"]) - 1
want = d["cases"]["one_off_a40_f0.25"]["B65_p50_change"]
print(f"\n25% a los 40: recalculado {got:+.4%} / "
      f"guardado {want:+.4%}")
