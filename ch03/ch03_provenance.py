"""3장 (b) 원자료의 지문을 확인하고, 읽기 함수가 남긴 채움 기록을 본다."""
import hashlib
import json
import os
import sys
from pathlib import Path

root = os.environ.get("AIPORT_ROOT")
if not root:
    print("연구 코드가 없으면 ch03/out/ 출력을 읽는다")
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
print(f"기록 {len(prov)}건: 지문 일치 {same}, 다름 {other}, 파일 없음 {absent}")

for c in ("cl", "mx", "pe", "co"):
    fills = []
    df = (L.build_sample(c, fills=fills) if c in ("cl", "mx")
          else SV.build_sample_v2(c, fills=fills))
    a = df.attrs
    print(f"\n{c} {a['from']}~{a['to']} {a['months']}개월 "
          f"빈칸 {int(df.isna().sum().sum())}")
    for x in a["fills"]:
        extra = (f"이어 쓴 {x['carried_months']}개월" if "carried_months" in x
                 else f"보간 {x['interpolated_months']}"
                 if "interpolated_months" in x
                 else f"{x.get('from', '')}부터 다른 자료로 이음")
        print("  ", x["series"], "-", extra)
