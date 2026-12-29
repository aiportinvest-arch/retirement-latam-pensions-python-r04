"""Recalcula la celda base de Chile y compara el CE propio y el motor."""
import json
import os
import sys
from pathlib import Path

root = os.environ.get("AIPORT_ROOT")
if not root:
    print("sin el código de investigación, lea las salidas de "
          "ch09/out/")
    sys.exit(2)
sys.path.insert(0, str(Path(root) / "book_latam" / "experiments"))
import numpy as np  # noqa: E402
import latam as L  # noqa: E402  (antes que engine)
import latam_v2 as V  # noqa: E402
import engine as E  # noqa: E402
import mortality as M  # noqa: E402
import q1_rp_rv as Q1  # noqa: E402


def my_ce(C, S, gamma=3.12, c_ref=0.04, floor=0.030):
    s = S[:C.shape[1]]
    u = np.maximum(C, 0.1 * c_ref) ** (1 - gamma) / (1 - gamma)
    per = u @ s / s.sum()
    w = np.where((C < floor).any(axis=1), 2 / 3, 1 / 3)
    return float(((1 - gamma) * (w @ per) / w.sum()) ** (1 / (1 - gamma)))


S = E.survival(M.base_table("cl")["q"]["u"], 65)
r = Q1.r_real_base("cl")
g, _ = Q1.growth(L.build_sample("cl"), L.SEEDS["cl"], 65, L.POST_EQUITY["cl"])
price = L.adue(S, 0, r) * 1.05
ref = json.loads((L.LATAM / "results" / "cl" / "q1" / "results.json")
                 .read_text(encoding="utf-8"))["cells"]["base_local"]["rules"]
print(f"{'regl':4} {'CE':>6} {'propio':>6} {'arch.':>6} {'faltan.':>7}"
      f" {'p10':>5} {'p50':>5} {'p90':>5}")
for k in ("RP", "RV", "MIX", "W2"):
    res = L.run_draw(g, S, k, r_tech=r, rv_price=price)
    m = L.metrics(res, S)
    assert abs(m["ce"] - ref[k]["ce"]) < 1e-6  # difiere el último dígito
    sf = V.shortfall(res["c"], S, 0.030).mean()
    w = m["withdraw_real"]
    print(f"{k:4} {m['ce'] * 100:5.2f}% {my_ce(res['c'], S) * 100:5.2f}%"
          f" {ref[k]['ce'] * 100:5.2f}% {sf * 100:6.3f}%"
          f" {w['p10'] * 100:5.2f} {w['p50'] * 100:5.2f}"
          f" {w['p90'] * 100:5.2f}")

print("\ntrayectorias con años bajo 3% hasta los 110 / p_min"
      " ponderado por supervivencia")
for k in ("RP", "RV", "MIX", "W2"):
    res = L.run_draw(g, S, k, r_tech=r, rv_price=price)
    short = (res["c"] < 0.030).any(axis=1)
    w = np.where(short, 2 / 3, 1 / 3)
    print(f"  {k:4} cortas {short.mean() * 100:5.1f}%  "
          f"peso en CE {w[short].sum() / w.sum() * 100:5.1f}%  "
          f"p_min {L.metrics(res, S)['p_min'] * 100:5.1f}%")
