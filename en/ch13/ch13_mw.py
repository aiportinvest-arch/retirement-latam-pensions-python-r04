"""Two yardsticks: check the median-income break-even and the CE
curve roots against the files."""
import json
import os
import sys
from pathlib import Path

root = os.environ.get("AIPORT_ROOT")
if not root:
    print("No research code: read ch13/out/ch13_mw.txt")
    sys.exit(2)
B = Path(root) / "book_latam"
sys.path.insert(0, str(B / "experiments"))
import latam as L  # noqa: E402
import latam_v2 as V  # noqa: E402
import numpy as np  # noqa: E402


def load(*p):
    return json.loads((B / "results").joinpath(*p).read_text("utf-8"))


stored = load("posthoc", "results.json")["mw_median_income_breakeven"]
print("median yardstick: MW = RP p50 x fair factor")
for c in ("cl", "mx"):
    cell = load(c, "q1", "results.json")["cells"]["base_local"]
    fair = cell["rv_price"] / 1.05
    p50 = cell["rules"]["RP"]["withdraw_real"]["p50"]
    mw = p50 * fair
    print("%s fair %.3f p50 %.3f%% -> MW %.3f (file %.3f)" % (
        c, fair, p50 * 100, mw, stored[c]["mw"]))
    print("   MW 0.95 -> price %.3f, base price (5%% load) %.3f" % (
        fair / 0.95, cell["rv_price"]))

print("CE yardstick: root of RV - RP (stored p4 curves, re-inverted)")
for c in ("cl", "mx", "pe", "co"):
    m = load("p4", "jobs", f"{c}_local_base_nat.json")["cells"]["base"]
    cur = m["mw_curves"]
    for key in ("RV_minus_RP", "RV_minus_W4a_matched"):
        out = V.local_invert(np.array(cur["mw"]), np.array(cur[key]))
        was = cur["breakeven_" + key]["root"]
        txt = "none" if out["root"] is None else "%.3f" % out["root"]
        same = out["root"] == was or abs(out["root"] - was) < 1e-9
        print("%s %-21s root %-5s match %s" % (c, key, txt, same))
    print("   RV-RP at MW 0.40: %+.2f%%p" % (cur["RV_minus_RP"][0] * 100))
