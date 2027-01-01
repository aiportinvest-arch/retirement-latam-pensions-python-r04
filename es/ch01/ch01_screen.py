"""Cap. 1 (b) Revisa en latam.json, el archivo que lee la pantalla,
los ingredientes de la primera pantalla."""
import json
import os
import re
import sys
from pathlib import Path

root = os.environ.get("AIPORT_ROOT")
if not root:
    print("Sin el código de investigación, lea ch01/out/ch01_screen.txt")
    sys.exit(2)
path = Path(root) / "site" / "data" / "latam" / "latam.json"
D = json.loads(path.read_text(encoding="utf-8"))


def plain(s: str) -> str:
    return re.sub(r"<[^>]+>", "", s)


print("estado", D["status"], "| generado", D["generated_at"])
print("tablas", len(D["tables"]), "| países", len(D["countries"]))
for c, t in D["countries"].items():
    print(f"{c} {t['name']['es']} : {t['ch']['es']}")
six = D["chart"]["six"]
for i, c in enumerate(six["countries"]):
    print(f"{c} tasa real {six['r_real'][i]}% "
          f"renta vitalicia {six['payout'][i]}% "
          f"retiro programado p_min {six['pmin'][i]:.0f}%")
for i, line in enumerate(D["text"]["six"]["together"]["es"], 1):
    print(i, plain(line)[:64] + "…")
for row in D["tables"]["cl_verdict"]["rows"]["es"]:
    print("Chile", plain(row[0]), "->", plain(row[1]))
