"""Recalcula la celda base del q2 de Chile y la compara."""
import json
import os
import sys
from pathlib import Path

root = os.environ.get("AIPORT_ROOT")
if not root:
    print("sin el código de investigación, lea las salidas de "
          "ch14/out/")
    sys.exit(2)
B = Path(root) / "book_latam"
sys.path.insert(0, str(B / "experiments"))
import latam as L  # noqa: E402
import engine as E  # noqa: E402
import mortality as M  # noqa: E402
import q2_default_path as Q2  # noqa: E402

res = json.loads((B / "results/cl/q2/results.json").read_text("utf-8"))
mort = M.base_table("cl")
S = E.survival(mort["q"]["u"], 65)
st = Q2.strategies("cl", True)
rows = L.build_sample("cl")
sim = Q2.simulate(rows, L.SEEDS["cl"], S, res["r_tech"], st)
now = Q2.summarize(sim, S)
old = res["cells"]["base_local"]

print("c_ref %.3f  floor %.3f" % (now["c_ref"], 0.75 * now["c_ref"]))
for name, x in now["strategies"].items():
    o = old["strategies"][name]
    print("%-16s B65 p50 %6.1f (arch %6.1f) CE %5.2f p_min %.2f" % (
        name, x["B65"]["p50"], o["B65"]["p50"], x["ce"], x["p_min"]))
d = now["default_vs_6040"]
print("diff %.3f ci [%.3f, %.3f] %s" % (d["diff"], *d["ci95"],
                                        d["verdict"]))
B65 = {k: sim[k]["B65"] for k in ("default", "6040")}
low = (B65["default"] < B65["6040"]).mean()
print("misma trayectoria, saldo menor en la ruta: %.1f%%" % (low * 100))
print("veredicto guardado:", res["verdict_default_vs_6040"]["label"])
