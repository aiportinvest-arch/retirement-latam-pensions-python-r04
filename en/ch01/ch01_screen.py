"""Ch. 1 (b) Check what the first screen is built from, in the
latam.json file that the screens read."""
import json
import os
import re
import sys
from pathlib import Path

root = os.environ.get("AIPORT_ROOT")
if not root:
    print("No research code: read the saved output file")
    sys.exit(2)
path = Path(root) / "site" / "data" / "latam" / "latam.json"
D = json.loads(path.read_text(encoding="utf-8"))


def plain(s: str) -> str:
    return re.sub(r"<[^>]+>", "", s)


print("status", D["status"], "| built", D["generated_at"])
print("tables", len(D["tables"]), "| countries", len(D["countries"]))
for c, t in D["countries"].items():
    print(f"{c} {t['name']['en']}: {t['ch']['en']}")
six = D["chart"]["six"]
for i, c in enumerate(six["countries"]):
    print(f"{c} real rate {six['r_real'][i]}% "
          f"life annuity {six['payout'][i]}% "
          f"programmed withdrawal p_min {six['pmin'][i]:.0f}%")
for i, line in enumerate(D["text"]["six"]["together"]["en"], 1):
    print(i, plain(line)[:60] + "…")
for row in D["tables"]["cl_verdict"]["rows"]["en"]:
    print("Chile", plain(row[0]), "->", plain(row[1]))
