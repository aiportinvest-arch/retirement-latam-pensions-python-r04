"""Recalcula las diferencias entre administradoras y las compara."""
import json
import os
import sys
from pathlib import Path

root = os.environ.get("AIPORT_ROOT")
if not root:
    print("Sin el código de investigación: lea ch16/out/ch16_read.txt")
    sys.exit(2)
B = Path(root) / "book_latam"
sys.path.insert(0, str(B / "experiments"))
import latam as L  # noqa: E402
import latam_v2 as V  # noqa: E402
import v2_q3x as X  # noqa: E402
from q3_providers import fv, spread_effect  # noqa: E402


def load(p):
    return json.loads((B / p).read_text("utf-8"))


res = load("results/q3/results.json")
src = load("data/raw/q3_screens_2026-09-28.json")
bad, n = 0.0, 0
for fund, tab in src["cl_returns"]["table"].items():
    vals = [r[3] for k, r in tab.items()
            if k != "SISTEMA" and r[3] is not None]
    now = spread_effect(vals)
    for key in ("balance_change_max_min", "balance_change_p75_p25"):
        bad = max(bad, abs(now[key] - res["cl"][fund][key]))
    n += 1
    print("cl %s n=%d %.1f%% / %.1f%%" % (
        fund, now["n"], now["balance_change_p75_p25"] * 100,
        now["balance_change_max_min"] * 100))
print("cl funds %d  max|d| %.1e" % (n, bad))
infl = res["mx"]["cpi_growth_10y"]
tab = src["mx_irn"]["table"]["SB Inicial"]
now = spread_effect([r[2] - 100 * infl for r in tab.values()])
print("mx Inicial n=%d max-min %.1f%% (file %.1f%%)" % (
    now["n"], now["balance_change_max_min"] * 100,
    res["mx"]["SB Inicial"]["balance_change_max_min"] * 100))
r = res["mx"]["SB 90-94"]["median"]
f = res["mx"]["fee"]
print("mx fee %.2f%%p -> %.2f%%" % (
    f["dr"] * 100, (fv(r + f["dr"] / 2) / fv(r - f["dr"] / 2) - 1) * 100))
saved = load("results/v2/q3x.json")
pe = X.sbs_real_annualized(X.SBS / X.PE_FILES["3"])
lab = max(pe["horizons"], key=X.years)
now = spread_effect(pe["horizons"][lab])
print("pe fund 3 n=%d years=%d max-min %.1f%% (file %.1f%%)" % (
    pe["n_afp"], X.years(lab), now["balance_change_max_min"] * 100,
    saved["pe"]["3"]["balance_change_max_min"] * 100))
co = X.sfc_real(X.SFC)
for name, vals in co["funds"].items():
    now = spread_effect(vals)
    was = saved["co"][name]["balance_change_max_min"]
    print("co %-12s n=%d %5.1f%% coincide %s" % (
        name.split()[1][:12], co["n_afp"],
        now["balance_change_max_min"] * 100,
        abs(now["balance_change_max_min"] - was) < 1e-9))
