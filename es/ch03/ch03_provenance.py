"""Cap. 3 (b) Comprueba las huellas de los datos crudos y lee el
registro de rellenos que dejan las funciones de lectura."""
import hashlib
import json
import os
import sys
from pathlib import Path

root = os.environ.get("AIPORT_ROOT")
if not root:
    print("Sin el código de investigación, lea ch03/out/ch03_provenance.txt")
    sys.exit(2)
B = Path(root) / "book_latam"
sys.path.insert(0, str(B / "experiments"))
import latam as L            # noqa: E402
import samples_v2 as SV      # noqa: E402

prov = json.loads((B / "data" / "provenance.json")
                  .read_text(encoding="utf-8"))
same = other = absent = 0
for name, p in prov.items():
    f = B / p["file"]
    if not f.exists():
        absent += 1
        continue
    digest = hashlib.sha256(f.read_bytes()).hexdigest()
    same += digest == p["sha256"]
    other += digest != p["sha256"]
print(f"{len(prov)} registros: huella igual {same}, distinta {other}, "
      f"sin archivo {absent}")

for c in ("cl", "mx", "pe", "co"):
    fills = []
    df = (L.build_sample(c, fills=fills) if c in ("cl", "mx")
          else SV.build_sample_v2(c, fills=fills))
    a = df.attrs
    print(f"\n{c} {a['from']}~{a['to']} {a['months']} meses "
          f"huecos {int(df.isna().sum().sum())}")
    for x in a["fills"]:
        extra = (f"{x['carried_months']} meses arrastrados"
                 if "carried_months" in x
                 else f"interpolado {x['interpolated_months']}"
                 if "interpolated_months" in x
                 else f"otra fuente desde {x.get('from', '')}")
        print("  ", x["series"], "-", extra)
