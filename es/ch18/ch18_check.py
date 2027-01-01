"""Rehace la razón de saldos y la unión de veredictos de q2.json."""
import json
import os
import sys
from pathlib import Path

ROOT = os.environ.get("AIPORT_ROOT")
if not ROOT:
    print("Sin el código de investigación: lea ch18/out/ch18_check.txt")
    sys.exit(2)
ROOT = Path(ROOT)
sys.path.insert(0, str(ROOT / "book_latam" / "experiments"))
import latam as L  # noqa: E402
import v2_q2 as Q  # noqa: E402

pe = ROOT / "book_latam" / "results" / "v2" / "pe" / "q2.json"
d = json.loads(pe.read_text(encoding="utf-8"))
st = Q.strategies("pe", True)
print("Peso en acciones por estrategia (a los 25/60/65)")
for name, f in st.items():
    ws = [Q.w_of(f(a)) for a in (25, 60, 65)]
    eq = [round(float(w[0] + w[1]), 2) for w in ws]
    print(f"  {name:<17}{eq}")
C = d["cells"]
print("\ncelda            saldo a 65   dif. CE   veredicto")
for nm, c in C.items():
    s = c["strategies"]
    ratio = s["default"]["B65"]["p50"] / s["6040"]["B65"]["p50"]
    v = c["default_vs_6040"]
    print(f"{nm:<17}{ratio - 1:+8.1%}  {v['diff']:8.2f}  "
          f"{v['verdict']}")


def judge(nm):
    return C[nm]["default_vs_6040"]["verdict"]


base = L.combine(judge("base_local"), judge("base_usd"))
sens = []
for nm in C:
    if nm.endswith("_local") and nm != "base_local":
        other = nm.replace("_local", "_usd")
        sens.append(L.combine(judge(nm),
                              judge(other if other in C else "base_usd")))
print("\nVeredicto unido:", L.downgrade(base, sens))
print("Veredicto guardado:", d["verdict_default_vs_6040"])
