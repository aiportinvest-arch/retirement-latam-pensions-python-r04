# 화면 자료 latam.json 을 결과 파일·등록부와 대조한다
import json
import os
import re
import sys
from pathlib import Path

root = os.environ.get("AIPORT_ROOT")
if not root:
    print("연구 코드가 없으면 ch25/out/ 출력을 읽는다")
    sys.exit(2)
ROOT = Path(root)
B = ROOT / "book_latam"
SITE = ROOT / "site"


def load(p):
    return json.loads(p.read_text(encoding="utf-8"))


D = load(SITE / "data" / "latam" / "latam.json")
rows = sum(len(t["rows"]["ko"]) for t in D["tables"].values())
print(f"상태 {D['status']}, 표 {len(D['tables'])}개, 줄 {rows}개")


def results(c):
    if c in ("cl", "mx"):
        return load(B / "results" / c / "q1" / "results.json")
    return load(B / "results" / "v2" / c / "q1.json")


checked = bad = 0
for c in ("cl", "mx", "pe", "co"):
    cell = results(c)["cells"]["base_local"]
    for r in D["chart"][c]["rules"]:                 # 막대 그림의 숫자
        m = cell["rules"][r["id"]]
        checked += 2
        bad += abs(m["ce"] * 100 - r["ce"]) > 0.006
        bad += abs(m["p_min"] * 100 - r["pmin"]) > 0.51
    for row in D["tables"][f"{c}_diff"]["rows"]["ko"]:  # 차이 표의 글자
        code = re.sub(r"<[^>]+>", "", row[0])
        if code not in cell["vs_RP"]:
            continue
        x = cell["vs_RP"][code]
        nums = re.findall(r"-?\d+\.\d+", row[1].replace("−", "-"))
        want = [x["diff"], *x["ci95"]]
        checked += 3
        bad += sum(abs(float(a) - b * 100) > 0.0051
                   for a, b in zip(nums, want))
print(f"결과 파일과 맞댄 값 {checked}개, 어긋남 {bad}개")

reg = {json.loads(x)["hash"] for x in
       (B / "registry.jsonl").read_text(encoding="utf-8").splitlines() if x}
shown = []
for k in ("seal1", "seal2"):
    for row in D["tables"][k]["rows"]["en"]:
        shown += re.findall(r"\b[0-9a-f]{16}\b", row[2])
print(f"화면의 봉인 해시 {len(shown)}개, 등록부에 없는 것 "
      f"{len([h for h in shown if h not in reg])}개, 등록부 해시 {len(reg)}개")

js = (SITE / "lab" / "latam.js").read_text(encoding="utf-8")
months = dict(re.findall(r'(cl|mx|pe|co): "[^"]*?\((\d+)개월\)"', js))
for c, n in months.items():
    got = results(c)["sample"]["months"]
    print(f"{c} 화면 {n}개월 / 결과 파일 {got}개월")
