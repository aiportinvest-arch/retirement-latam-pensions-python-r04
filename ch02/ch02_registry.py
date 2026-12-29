"""2장 (b) 봉인 기록, 명세 파일, 결과 파일의 해시를 서로 맞춰 본다."""
import hashlib
import json
import os
import sys
from pathlib import Path

root = os.environ.get("AIPORT_ROOT")
if not root:
    print("연구 코드가 없으면 ch02/out/ 출력을 읽는다")
    sys.exit(2)
B = Path(root) / "book_latam"
lines = (B / "registry.jsonl").read_text(encoding="utf-8").splitlines()
reg = [json.loads(x) for x in lines if x.strip()]
known = {r["hash"]: r for r in reg}
print("기록 줄 수", len(reg), "| 서로 다른 해시", len(known))


def spec_hash(spec: dict) -> str:
    blob = json.dumps(spec, sort_keys=True, ensure_ascii=False)
    return hashlib.sha256(blob.encode()).hexdigest()[:16]


files = sorted((B / "specs").rglob("*.json"))
for f in files:
    h = spec_hash(json.loads(f.read_text(encoding="utf-8")))
    ok = "봉인됨" if h in known else "기록에 없음"
    print(f"{f.relative_to(B / 'specs').as_posix():<22}{h} {ok}")
print()
for name in ("cl/q1/results.json", "mx/q1/results.json",
             "v2/pe/q1.json", "v2/co/q1.json", "v2/brq1.json"):
    d = json.loads((B / "results" / name).read_text(encoding="utf-8"))
    sh = d["spec_hash"]
    good = all(h in known for h in sh.values())
    print(f"{name:<22}{'+'.join(sh)} -> {good}")
