"""Mexico q1: recompute the no-gap and public-floor cells and check."""
import json
import os
import sys
from pathlib import Path

root = os.environ.get("AIPORT_ROOT")
if not root:
    print("No research code: read ch12/out/ch12_read_mx.txt")
    sys.exit(2)
B = Path(root) / "book_latam"
sys.path.insert(0, str(B / "experiments"))
import latam as L  # noqa: E402
import engine as E  # noqa: E402
import mortality as M  # noqa: E402
import q1_rp_rv as Q1  # noqa: E402

res = json.loads((B / "results/mx/q1/results.json").read_text("utf-8"))
C = res["cells"]
mort = M.base_table("mx")
q = mort["q"]["u"]
S = E.survival(q, 65)
r0 = Q1.r_real_base("mx")
rows = L.build_sample("mx")
nog = L.drop_carried(rows, L.COUNTRY["mx"]["y10"])
print("months %d -> %d (dropped %d)" % (
    len(rows), len(nog), nog.attrs["dropped_carried"]["n"]))


def rerun(name, data, pub=0.0):
    g, _ = Q1.growth(data, L.SEEDS["mx"], 65, L.POST_EQUITY["mx"])
    cell = Q1.run_cell(g, S, q, 65, r0, 0.05, pub)
    old = C[name]["vs_RP"]["W2"]["diff"]
    new = cell["vs_RP"]["W2"]["diff"]
    print("%-13s W2-RP %+.3f%%p  file %+.3f  RP p_min %.3f" % (
        name, new * 100, old * 100, cell["rules"]["RP"]["p_min"]))


rerun("base_local", rows)
rerun("nogap_local", nog)
rerun("pub0.02_local", rows, pub=0.02)

print("cell           RV     MIX    W2   (CE diff, pp)")
for nm in C:
    if nm.endswith("_usd"):
        continue
    v = C[nm]["vs_RP"]
    print("%-14s %5.2f %6.2f %6.2f" % (
        nm, *(v[k]["diff"] * 100 for k in ("RV", "MIX", "W2"))))
print(res["verdicts_vs_RP"]["W2"]["label"])
