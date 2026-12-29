# Recalcula las celdas de estrés de México y las compara
import json
import os
import sys
from pathlib import Path

root = os.environ.get("AIPORT_ROOT")
if not root:
    print("Sin el código de investigación, lea ch22/out/")
    sys.exit(2)
exp = Path(root) / "book_latam" / "experiments"
sys.path.insert(0, str(exp))

import numpy as np                     # noqa: E402
import latam as L                      # noqa: E402  (antes de engine)
import engine as E                     # noqa: E402
import q5_stress as Q5                 # noqa: E402

saved = json.loads((exp.parent / "results" / "q5" / "results.json")
                   .read_text(encoding="utf-8"))["q1"]["mx"]
now = Q5.q1_stress("mx")               # no escribe archivos
WORD = {"better": "mejor", "worse": "peor",
        "indistinct": "no se distingue"}
worst = 0.0
for tag in ("inflation", "fx"):
    for k in ("RV", "MIX", "W2"):
        a, b = now[tag][k], saved[tag][k]
        gap = max(abs(x - y) for x, y in zip(a["ci95"], b["ci95"]))
        worst = max(worst, gap)
        lo, hi = a["ci95"]
        word = WORD.get(a["verdict"], a["verdict"])
        print(f"{tag:9s} {k:3s} {lo:+.4f}~{hi:+.4f} {word}")
print(f"Máxima diferencia con lo guardado {worst:.1e}")

# Qué trayectorias son: precios y peso en los primeros 10 años
rows = L.build_sample("mx")
Y = E.MAX_AGE - 65 + 1
p, fx, _ = L.make_paths_x(rows, 10000, E.PRE_YEARS + Y, L.SEEDS["mx"])
a, b = E.PRE_YEARS, E.PRE_YEARS + 10
for name, x in (("Precios", p.cpi_gross), ("Pesos por dólar", fx)):
    c = np.prod(x[:, a:b], axis=1)
    q = np.percentile(c, [50, 90, 100])
    print(f"{name} (x en 10 años): mediana {q[0]:.2f} "
          f"p90 {q[1]:.2f} máx {q[2]:.2f}")
