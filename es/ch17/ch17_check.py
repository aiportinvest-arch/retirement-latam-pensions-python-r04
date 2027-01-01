"""Contrasta las cifras del libro con q1.json y con run_cell."""
import json
import os
import sys
from pathlib import Path

ROOT = os.environ.get("AIPORT_ROOT")
if not ROOT:
    print("Sin el código de investigación: lea ch17/out/ch17_check.txt")
    sys.exit(2)
ROOT = Path(ROOT)
sys.path.insert(0, str(ROOT / "book_latam" / "experiments"))
import latam as L  # noqa: E402  (antes de engine)
import engine as E  # noqa: E402
import samples_v2 as SV  # noqa: E402
import v2_q1 as Q  # noqa: E402

res = ROOT / "book_latam" / "results" / "v2" / "pe" / "q1.json"
saved = json.loads(res.read_text(encoding="utf-8"))
base = saved["cells"]["base_local"]
print("Pago de la renta vitalicia:", f"{1 / base['rv_price']:.2%}")
rows = SV.build_sample_v2("pe")
r0 = SV.r_real_sealed("pe")
mort = Q.M.base_table("pe")
cell = Q.run_cell("pe", rows, SV.SEEDS["pe"], mort, r=r0,
                  load=0.05, s=1.0)
print("regla CE(guard.) CE(recalc.) p_min")
for k, m in base["rules"].items():
    again = cell["rules"][k]["ce"]
    print(f"{k:<5} {m['ce']:8.3%} {again:9.3%} {m['p_min']:7.1%}")
c65 = base["curves"]["LUMP"]["50"][0]
rp65 = base["curves"]["RP"]["50"][0]
print("Retiro 95.5% a los 65:", f"{c65:.2%} =",
      f"0.955*4% + 0.045*{rp65:.2%} = {0.955 * 0.04 + 0.045 * rp65:.2%}")
loc = base["vs_RP"]
usd = saved["cells"]["base_usd"]["vs_RP"]
for k in loc:
    j = L.combine(loc[k]["verdict"], usd[k]["verdict"])
    flips = []
    for nm, c in saved["cells"].items():
        if nm.startswith("base_") or nm.endswith("_rep"):
            continue
        if not nm.endswith("_local"):
            continue
        other = saved["cells"].get(nm.replace("_local", "_usd"),
                                   saved["cells"]["base_usd"])
        v = L.combine(c["vs_RP"][k]["verdict"],
                      other["vs_RP"][k]["verdict"])
        if v != j:
            flips.append(nm.replace("_local", ""))
    print(f"{k:<5} veredicto={j}; "
          f"celdas que cambian={flips or 'ninguna'}")


def yearly(x):
    return (1 + x).prod() ** (12 / len(x)) - 1


print("\nRendimiento real anual (%s)"
      % "acc. EE. UU.; acc. locales; bono 10a; corto")
for name, smp in (("Perú", rows),
                  ("EE. UU. largo", E.load_samples()["usd"])):
    inf = yearly(smp["CPI"])
    vals = [(1 + yearly(smp[k])) / (1 + inf) - 1
            for k in ("US_EQ", "KR_EQ", "KR_BOND", "CASH")]
    print(f"  {name}: " + " ".join(f"{v:+.1%}" for v in vals))
f1 = saved["cells"]["fund1_local_rep"]["rules"]["RP"]
print(f"Fondo 1 tras jubilarse: CE del retiro progr. {f1['ce']:.2%}"
      f" p_min {f1['p_min']:.0%}")
