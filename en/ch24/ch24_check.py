# Recompute Brazil's 108 cases with case() and compare with the file
import json
import os
import sys
from pathlib import Path

root = os.environ.get("AIPORT_ROOT")
if not root:
    print("Without the research code, read "
          "ch24/out/ch24_check.txt")
    sys.exit(2)
base = Path(root) / "book_latam"
sys.path.insert(0, str(base / "experiments"))
import v2_brq1 as B                                   # noqa: E402

table = json.loads((base / "data" / "derived" / "br_ir_2026.json")
                   .read_text(encoding="utf-8"))
saved = json.loads((base / "results" / "v2" / "brq1.json")
                   .read_text(encoding="utf-8"))["cases"]
spec = json.loads((base / "specs" / "v2" / "brq1.json")
                  .read_text(encoding="utf-8"))["real_return"]
rates = {f"r{x:.3f}": x                    # keys are rounded to 3 places
         for x in (spec["base_value"], *spec["sensitivity"])}
worst = 0.0
for key, row in saved.items():
    r, n, m, who = key.split("_")
    now = B.case(int(n[1:]), int(m[1:]), rates[r], B.OTHER[who], table)
    for k in ("after_tax_regressive", "after_tax_progressive"):
        worst = max(worst, abs(now[k] - row[k]))
print(f"{len(saved)} cases, largest gap from stored {worst:.1e}")
for who in B.OTHER:
    rows = [v for k, v in saved.items()
            if k.startswith("r0.044") and k.endswith(who)]
    prog = sum(v["after_tax_progressive"] > v["after_tax_regressive"]
               for v in rows)
    lo = min(v["after_tax_progressive"] for v in rows)
    hi = max(v["after_tax_progressive"] for v in rows)
    print(f"other income {who:6s}: progressive keeps more in {prog:2d}"
          f" of 12, share {lo:.3f}-{hi:.3f}")
reg = [v["after_tax_regressive"] for k, v in saved.items()
       if k.startswith("r0.044")]
print(f"regressive share (real 4.41%) {min(reg):.3f}-{max(reg):.3f}")
for income in (3000, 5000, 6000, 7350, 12000):
    print(f"monthly taxable income R$ {income:6d}: tax R$ "
          f"{B.monthly_tax(income, table):8.2f}")
