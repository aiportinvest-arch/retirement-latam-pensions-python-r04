"""Check Colombia q1 and q2 results; recompute the base cell."""
import json
import os
import sys
from pathlib import Path

ROOT = os.environ.get("AIPORT_ROOT")
if not ROOT:
    print("No research code: read the output in ch20/out/")
    sys.exit(2)
ROOT = Path(ROOT)
sys.path.insert(0, str(ROOT / "book_latam" / "experiments"))
import latam as L  # noqa: E402
import engine as E  # noqa: E402
import samples_v2 as SV  # noqa: E402
import v2_q1 as Q  # noqa: E402

base = ROOT / "book_latam" / "results" / "v2" / "co"
q1 = json.loads((base / "q1.json").read_text(encoding="utf-8"))
q2 = json.loads((base / "q2.json").read_text(encoding="utf-8"))
cell = q1["cells"]["base_local"]
print("sample", q1["sample"]["from"], q1["sample"]["to"],
      "payout rate", f"{1 / cell['rv_price']:.2%}")
rows = SV.build_sample_v2("co", require_cash=False)
r0 = SV.r_real_sealed("co")
again = Q.run_cell("co", rows, SV.SEEDS["co"], Q.M.base_table("co"),
                   r=r0, load=0.05, s=1.0)
for k, v in again["vs_RP"].items():
    w = cell["vs_RP"][k]
    print(f"{k:<4} diff saved {w['diff']:.4%} rerun {v['diff']:.4%}")
flips = [nm for nm, c in q1["cells"].items()
         if c["vs_RP"]["W2"]["verdict"] != "better"]
print("cells where fixed 4% is not 'better':", flips)
print("\nDefault path - 60/40 (x yearly contribution)")
for nm, c in q2["cells"].items():
    v = c["default_vs_6040"]
    s = c["strategies"]
    b = s["default"]["B65"]["p50"] / s["6040"]["B65"]["p50"] - 1
    print(f"  {nm:<16}{v['diff']:7.2f} {v['verdict']:<6} balance {b:+.1%}")
print("merged verdict:", q2["verdict_default_vs_6040"]["label"])


def yearly(x):
    return (1 + x).prod() ** (12 / len(x)) - 1


print("\nReal return a year (%s)" % "US eq, local eq, 10y, cash")
for name, smp in (("Colombia", rows), ("Long US", E.load_samples()["usd"])):
    inf = yearly(smp["CPI"])
    vals = [(1 + yearly(smp[k])) / (1 + inf) - 1
            for k in ("US_EQ", "KR_EQ", "KR_BOND", "CASH")]
    print(f"  {name}: " + " ".join(f"{v:+.1%}" for v in vals))
