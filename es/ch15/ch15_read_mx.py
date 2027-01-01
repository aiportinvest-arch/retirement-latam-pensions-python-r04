"""México q2: comprueba la función de la ruta y recalcula dos celdas."""
import json
import os
import sys
from pathlib import Path

root = os.environ.get("AIPORT_ROOT")
if not root:
    print("Sin el código de investigación: lea ch15/out/ch15_read_mx.txt")
    sys.exit(2)
B = Path(root) / "book_latam"
sys.path.insert(0, str(B / "experiments"))
import latam as L  # noqa: E402
import engine as E  # noqa: E402
import mortality as M  # noqa: E402
import q2_default_path as Q2  # noqa: E402

res = json.loads((B / "results/mx/q2/results.json").read_text("utf-8"))
S = E.survival(M.base_table("mx")["q"]["u"], 65)
rows = L.build_sample("mx")
for age in (25, 40, 50, 60, 65):
    print("age %d equity %.4f" % (age, L.mx_default_equity(age)))
for name, scale in (("base_local", 1.0), ("mxscale0.75_local", 0.75)):
    st = Q2.strategies("mx", True, scale)
    sim = Q2.simulate(rows, L.SEEDS["mx"], S, res["r_tech"], st)
    now = Q2.summarize(sim, S)
    old = res["cells"][name]["strategies"]["default"]["B65"]["p50"]
    x = now["strategies"]["default"]
    print("%-18s B65 p50 %.1f (file %.1f) diff %.2f" % (
        name, x["B65"]["p50"], old, now["default_vs_6040"]["diff"]))
nog = L.drop_carried(rows, L.COUNTRY["mx"]["y10"])
print("muestra sin meses arrastrados:", len(nog), "meses; archivo:",
      res["nogap_sample"]["months"])
print("celda              CE_def CE_6040   p50  veredicto")
for nm, c in res["cells"].items():
    a = c["strategies"]["default"]
    b = c["strategies"]["6040"]
    ratio = a["B65"]["p50"] / b["B65"]["p50"] - 1
    print("%-18s %6.2f %7.2f %5.0f%%  %s" % (
        nm, a["ce"], b["ce"], ratio * 100,
        c["default_vs_6040"]["verdict"]))
