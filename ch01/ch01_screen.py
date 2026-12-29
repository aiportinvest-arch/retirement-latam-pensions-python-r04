"""1장 (b) 화면이 읽는 latam.json 에서 첫 화면의 재료를 확인한다."""
import json
import os
import re
import sys
from pathlib import Path

root = os.environ.get("AIPORT_ROOT")
if not root:
    print("연구 코드가 없으면 ch01/out/ 출력을 읽는다")
    sys.exit(2)
path = Path(root) / "site" / "data" / "latam" / "latam.json"
D = json.loads(path.read_text(encoding="utf-8"))


def plain(s: str) -> str:
    return re.sub(r"<[^>]+>", "", s)


print("상태", D["status"], "| 만든 날", D["generated_at"])
print("표", len(D["tables"]), "개 | 나라", len(D["countries"]), "곳")
for c, t in D["countries"].items():
    print(f"{c} {t['name']['ko']} : {t['ch']['ko']}")
six = D["chart"]["six"]
for i, c in enumerate(six["countries"]):
    print(f"{c} 실질 이율 {six['r_real'][i]}% "
          f"종신연금 {six['payout'][i]}% "
          f"계획 인출 p_min {six['pmin'][i]:.0f}%")
for i, line in enumerate(D["text"]["six"]["together"]["ko"], 1):
    print(i, plain(line)[:48] + "…")
for row in D["tables"]["cl_verdict"]["rows"]["ko"]:
    print("칠레", plain(row[0]), "->", plain(row[1]))
