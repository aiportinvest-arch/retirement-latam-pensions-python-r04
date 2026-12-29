"""Ch. 3 (b) Check the fingerprints of the raw files and read the
fill log left by the reading functions."""
import hashlib
import json
import os
import sys
from pathlib import Path

root = os.environ.get("AIPORT_ROOT")
if not root:
    print("No research code: read the saved output file")
    sys.exit(2)
B = Path(root) / "book_latam"
sys.path.insert(0, str(B / "experiments"))
import latam as L            # noqa: E402
import samples_v2 as SV      # noqa: E402

prov = json.loads((B / "data" / "provenance.json").read_text(encoding="utf-8"))
same = other = absent = 0
for name, p in prov.items():
    f = B / p["file"]
    if not f.exists():
        absent += 1
        continue
    digest = hashlib.sha256(f.read_bytes()).hexdigest()
    same += digest == p["sha256"]
    other += digest != p["sha256"]
print(f"{len(prov)} records: hash match {same}, differ {other}, "
      f"file absent {absent}")

for c in ("cl", "mx", "pe", "co"):
    fills = []
    df = (L.build_sample(c, fills=fills) if c in ("cl", "mx")
          else SV.build_sample_v2(c, fills=fills))
    a = df.attrs
    print(f"\n{c} {a['from']}~{a['to']} {a['months']} months "
          f"blanks {int(df.isna().sum().sum())}")
    for x in a["fills"]:
        extra = (f"carried {x['carried_months']} months" if "carried_months" in x
                 else f"interpolated {x['interpolated_months']}"
                 if "interpolated_months" in x
                 else f"joined to another source from {x.get('from', '')}")
        print("  ", x["series"], "-", extra)
