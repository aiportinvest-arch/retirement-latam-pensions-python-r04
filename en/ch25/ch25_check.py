# Check the screen data latam.json against results and registry
import json
import os
import re
import sys
from pathlib import Path

root = os.environ.get("AIPORT_ROOT")
if not root:
    print("Without the research code, read "
          "ch25/out/ch25_check.txt")
    sys.exit(2)
ROOT = Path(root)
B = ROOT / "book_latam"
SITE = ROOT / "site"


def load(p):
    return json.loads(p.read_text(encoding="utf-8"))


D = load(SITE / "data" / "latam" / "latam.json")
rows = sum(len(t["rows"]["en"]) for t in D["tables"].values())
print(f"status {D['status']}, {len(D['tables'])} tables, {rows} rows")


def results(c):
    if c in ("cl", "mx"):
        return load(B / "results" / c / "q1" / "results.json")
    return load(B / "results" / "v2" / c / "q1.json")


checked = bad = 0
for c in ("cl", "mx", "pe", "co"):
    cell = results(c)["cells"]["base_local"]
    for r in D["chart"][c]["rules"]:                 # bar chart numbers
        m = cell["rules"][r["id"]]
        checked += 2
        bad += abs(m["ce"] * 100 - r["ce"]) > 0.006
        bad += abs(m["p_min"] * 100 - r["pmin"]) > 0.51
    for row in D["tables"][f"{c}_diff"]["rows"]["en"]:  # difference table text
        code = re.sub(r"<[^>]+>", "", row[0])
        if code not in cell["vs_RP"]:
            continue
        x = cell["vs_RP"][code]
        nums = re.findall(r"-?\d+\.\d+", row[1].replace("−", "-"))
        want = [x["diff"], *x["ci95"]]
        checked += 3
        bad += sum(abs(float(a) - b * 100) > 0.0051
                   for a, b in zip(nums, want))
print(f"values compared with results {checked}, mismatches {bad}")

reg = {json.loads(x)["hash"] for x in
       (B / "registry.jsonl").read_text(encoding="utf-8").splitlines() if x}
shown = []
for k in ("seal1", "seal2"):
    for row in D["tables"][k]["rows"]["en"]:
        shown += re.findall(r"\b[0-9a-f]{16}\b", row[2])
print(f"seal hashes on screen {len(shown)}, not in registry "
      f"{len([h for h in shown if h not in reg])}, "
      f"registry hashes {len(reg)}")

js = (SITE / "lab" / "latam_en.js").read_text(encoding="utf-8")
months = dict(re.findall(r'(cl|mx|pe|co): "[^"]*?\((\d+) months\)"', js))
for c, n in months.items():
    got = results(c)["sample"]["months"]
    print(f"{c} screen {n} months / result file {got} months")
