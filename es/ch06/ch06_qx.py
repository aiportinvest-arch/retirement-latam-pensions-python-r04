"""Lee las tablas de mortalidad de los cuatro países y revisa la
supervivencia y la esperanza de vida."""
import csv
import json
import os
import sys
from pathlib import Path

root = os.environ.get("AIPORT_ROOT")
if not root:
    print("Sin el código de investigación, lea ch06/out/ch06_qx.txt")
    sys.exit(2)
DATA = Path(root) / "book_latam" / "data"
sys.path.insert(0, str(Path(root) / "book_latam" / "experiments"))
import latam as L  # noqa: E402  (antes que el motor)
import engine as E  # noqa: E402
import mortality as M  # noqa: E402

RAW = {"cl": ("wpp2024_lt_chl_mex_2024_2035.csv", "CHL"),
       "mx": ("wpp2024_lt_chl_mex_2024_2035.csv", "MEX"),
       "pe": ("wpp2024_lt_per_col_2026.csv", "PER"),
       "co": ("wpp2024_lt_per_col_2026.csv", "COL")}


def raw_q65(name: str, iso: str) -> float:
    with (DATA / "raw" / name).open(encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            key = (r["ISO3_code"], r["Sex"], r["Time"])
            if key == (iso, "Total", "2026") \
                    and int(float(r["AgeGrpStart"])) == 65:
                return float(r["qx"])
    raise ValueError(iso)


print(f"{'país':4} {'q65':>8} {'q85':>7} {'esp.':>6} {'S85':>6}"
      f" {'S95':>6} {'esp.0.85':>8} crudo")
for c in ("cl", "mx", "pe", "co"):
    base = M.base_table(c)
    alt = M.alt_table(c, base)
    q = base["q"]["u"]
    S = E.survival(q, 65)
    Sa = E.survival(alt["q"]["u"], 65)
    same = abs(raw_q65(*RAW[c]) - q[65]) < 1e-12
    print(f"{c:4} {q[65]:8.5f} {q[85]:7.4f} {S[1:].sum():6.2f}"
          f" {S[20]:6.3f} {S[30]:6.3f} {Sa[1:].sum():8.2f}"
          f" {'igual' if same else 'difiere'}")
    assert q[E.MAX_AGE] == 1.0 and len(q) == E.MAX_AGE + 1
    print(f"     base={base['key']}  sens={alt['key']}")

d = json.loads((DATA / "derived" / "qx_cl_wpp2024.json")
               .read_text("utf-8"))
u = d["qx"]["u"]
print("Chile q[99..101]:", round(u[99], 4), round(u[100], 4),
      round(u[101], 4))
print("constante desde los 100:",
      len({round(v, 12) for v in u[100:110]}) == 1)
for sex in ("m", "f"):
    S = E.survival(M.base_table("cl")["q"][sex], 65)
    print("Chile", sex, "esperanza de vida a los 65",
          round(float(S[1:].sum()), 2))
