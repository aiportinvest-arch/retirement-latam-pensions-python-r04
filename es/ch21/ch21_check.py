"""Lee q4 y rehace los caminos A y B con el código del estudio."""
import json
import os
import sys
from pathlib import Path

import numpy as np

ROOT = os.environ.get("AIPORT_ROOT")
if not ROOT:
    print("Sin el código de investigación, lea ch21/out/")
    sys.exit(2)
ROOT = Path(ROOT)
sys.path.insert(0, str(ROOT / "book_latam" / "experiments"))
import latam as L  # noqa: E402
import engine as E  # noqa: E402
import mortality as M  # noqa: E402
import q4_binational as Q  # noqa: E402

f = ROOT / "book_latam" / "results" / "us_mx" / "q4" / "results.json"
d = json.loads(f.read_text(encoding="utf-8"))
print("Muestra", d["sample"]["from"], d["sample"]["to"],
      d["sample"]["months"], "meses")
for name, cell in d["cells"].items():
    for k, m in cell["metrics"].items():
        print(f"{name} {k}: CE {m['ce']:.3f} p_min {m['p_min']:.3f}"
              f" ingreso p50 {m['withdraw_real']['p50']:.3f}")
df = Q.rows_joint()
Y = E.MAX_AGE - Q.AGE0 + 1
P = Q.draw_joint(df, Y, L.SEEDS["us_mx"])
# Tabla mexicana en lugar de la de SSA (solo cambia C)
S = E.survival(M.base_table("mx")["q"]["u"], Q.AGE0)
sim = Q.simulate(P, S, 2.0, d["r_tech_mx"])
for k in "AB":
    med = np.median(sim[k], axis=0)
    low = [62 + i for i in range(34) if med[i] < 0.5]
    span = f"{low[0]}~{low[-1]}" if low else "ninguno"
    print(f"{k} mediana: 62a {med[0]:.3f} 68a {med[6]:.3f}"
          f" 75a {med[13]:.3f} bajo 0.5: {span}")
for bal in (2.0, 5.0):
    b = Q.simulate(P, S, bal, d["r_tech_mx"])["B"]
    short = np.mean((b[:, :8] < 0.5).any(axis=1))
    print(f"Saldo {bal:.0f} B: bajo 0.5 entre 62 y 69 en {short:.1%}")
