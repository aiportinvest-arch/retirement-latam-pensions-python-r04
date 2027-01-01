"""Cap. 2 (b) Cruza los hashes del registro, de las especificaciones y
de los archivos de resultados."""
import hashlib
import json
import os
import sys
from pathlib import Path

root = os.environ.get("AIPORT_ROOT")
if not root:
    print("Sin el código de investigación, lea ch02/out/ch02_registry.txt")
    sys.exit(2)
B = Path(root) / "book_latam"
lines = (B / "registry.jsonl").read_text(encoding="utf-8").splitlines()
reg = [json.loads(x) for x in lines if x.strip()]
known = {r["hash"]: r for r in reg}
print("líneas del registro", len(reg), "| hashes distintos", len(known))


def spec_hash(spec: dict) -> str:
    blob = json.dumps(spec, sort_keys=True, ensure_ascii=False)
    return hashlib.sha256(blob.encode()).hexdigest()[:16]


files = sorted((B / "specs").rglob("*.json"))
for f in files:
    h = spec_hash(json.loads(f.read_text(encoding="utf-8")))
    ok = "sellada" if h in known else "no registrada"
    print(f"{f.relative_to(B / 'specs').as_posix():<22}{h} {ok}")
print()
for name in ("cl/q1/results.json", "mx/q1/results.json",
             "v2/pe/q1.json", "v2/co/q1.json", "v2/brq1.json"):
    d = json.loads((B / "results" / name).read_text(encoding="utf-8"))
    sh = d["spec_hash"]
    good = all(h in known for h in sh.values())
    print(f"{name:<22}{'+'.join(sh)} -> {good}")
