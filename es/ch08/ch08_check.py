"""Llama a run_draw y compara con los resultados de Chile y Perú."""
import json
import os
import sys
from pathlib import Path

root = os.environ.get("AIPORT_ROOT")
if not root:
    print("sin el código de investigación, lea las salidas de "
          "ch08/out/")
    sys.exit(2)
sys.path.insert(0, str(Path(root) / "book_latam" / "experiments"))
import numpy as np  # noqa: E402
import latam as L  # noqa: E402  (antes que engine)
import engine as E  # noqa: E402
import mortality as M  # noqa: E402
import q1_rp_rv as Q1  # noqa: E402
import samples_v2 as SV  # noqa: E402
import v2_q1 as V1  # noqa: E402

q = M.base_table("cl")["q"]["u"]
S = E.survival(q, 65)
r = Q1.r_real_base("cl")
price = L.adue(S, 0, r) * 1.05
g, _ = Q1.growth(L.build_sample("cl"), L.SEEDS["cl"], 65, L.POST_EQUITY["cl"])
ref = json.loads((L.LATAM / "results" / "cl" / "q1" / "results.json")
                 .read_text(encoding="utf-8"))["cells"]["base_local"]["rules"]
print("Chile, trayectorias", g.shape[0], "años", g.shape[1])
print(f"{'regl':4} {'p_min':>6} {'agota':>6} {'65':>6} {'85':>6} archivo")
for k in ("RP", "RV", "MIX", "W2"):
    res = L.run_draw(g, S, k, r_tech=r, rv_price=price)
    m = L.metrics(res, S)
    gap = abs(m["p_min"] - ref[k]["p_min"])
    med = np.median(res["c"], axis=0) * 100
    print(f"{k:4} {m['p_min'] * 100:5.1f}% {m['p_depleted_surv'] * 100:5.1f}%"
          f" {med[0]:5.2f}% {med[20]:5.2f}% dif p_min {gap:.1e}")

q = M.base_table("pe")["q"]["u"]
S = E.survival(q, 65)
rows = SV.build_sample_v2("pe", require_cash=True)
p, Y = V1.paths(rows, SV.SEEDS["pe"], 65, V1.N)
post = V1.real_growth(p, Y, V1.POST["pe"]["base"])
res = V1.lump(post, V1.real_growth(p, Y, V1.W6040), S, SV.r_real_sealed("pe"))
m = L.metrics(res, S)
ref = json.loads((L.LATAM / "results" / "v2" / "pe" / "q1.json")
                 .read_text(encoding="utf-8"))["cells"]["base_local"]["rules"]
print("\nPerú LUMP (retiro único de 95.5%)")
for key in ("p_min", "p_depleted_surv", "ce", "bequest_p50"):
    gap = abs(m[key] - ref["LUMP"][key])
    print(f"  {key:16} {m[key]:.6f}  archivo {ref['LUMP'][key]:.6f}"
          f"  dif {gap:.1e}")
