"""Cap. 4 (b) Arma las cuatro muestras con el código de investigación y
las compara con la hoja de control guardada."""
import json
import os
import sys
from pathlib import Path

root = os.environ.get("AIPORT_ROOT")
if not root:
    print("Sin el código de investigación, lea ch04/out/ch04_blocks.txt")
    sys.exit(2)
B = Path(root) / "book_latam"
sys.path.insert(0, str(B / "experiments"))
import latam as L            # noqa: E402
import samples_v2 as SV      # noqa: E402

chk = json.loads((B / "results" / "sample_check.json")
                 .read_text(encoding="utf-8"))
cols = ["US_EQ", "KR_EQ", "KR_BOND", "CASH", "CPI"]
for c in ("cl", "mx", "pe", "co"):
    df = L.build_sample(c) if c in ("cl", "mx") else SV.build_sample_v2(c)
    g = (1 + df[cols]).prod() ** (12 / len(df)) - 1
    print(f"{c} {len(df)} meses, dividendo {df.attrs['d']:.1%}")
    for k in cols:
        line = f"  {k:<8}nominal {g[k]:7.2%}"
        if k != "CPI":
            line += f"  real {(1 + g[k]) / (1 + g['CPI']) - 1:7.2%}"
        if c in chk:
            d = abs(g[k] - chk[c]["stats"][k]["cagr"])
            line += f"  dif. con control {d:.1e}"
        print(line)

lo = L.build_sample("cl", d=0.015)
hi = L.build_sample("cl", d=0.045)
gap = (hi["KR_EQ"] - lo["KR_EQ"]).mean()
print(f"\n3 pp más de dividendo = {gap:.4%} al mes (= 3% / 12)")
