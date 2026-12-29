# 브라질 108개 경우를 연구 코드의 case() 로 다시 계산해 결과 파일과 대조한다
import json
import os
import sys
from pathlib import Path

root = os.environ.get("AIPORT_ROOT")
if not root:
    print("연구 코드가 없으면 ch24/out/ 출력을 읽는다")
    sys.exit(2)
base = Path(root) / "book_latam"
sys.path.insert(0, str(base / "experiments"))
import v2_brq1 as B                                   # noqa: E402

table = json.loads((base / "data" / "derived" / "br_ir_2026.json")
                   .read_text(encoding="utf-8"))
saved = json.loads((base / "results" / "v2" / "brq1.json")
                   .read_text(encoding="utf-8"))["cases"]
spec = json.loads((base / "specs" / "v2" / "brq1.json")
                  .read_text(encoding="utf-8"))["real_return"]
rates = {f"r{x:.3f}": x                    # 열쇠는 셋째 자리로 반올림돼 있다
         for x in (spec["base_value"], *spec["sensitivity"])}
worst = 0.0
for key, row in saved.items():
    r, n, m, who = key.split("_")
    now = B.case(int(n[1:]), int(m[1:]), rates[r], B.OTHER[who], table)
    for k in ("after_tax_regressive", "after_tax_progressive"):
        worst = max(worst, abs(now[k] - row[k]))
print(f"경우 {len(saved)}개, 저장값과의 최대 차이 {worst:.1e}")
for who in B.OTHER:
    rows = [v for k, v in saved.items()
            if k.startswith("r0.044") and k.endswith(who)]
    prog = sum(v["after_tax_progressive"] > v["after_tax_regressive"]
               for v in rows)
    lo = min(v["after_tax_progressive"] for v in rows)
    hi = max(v["after_tax_progressive"] for v in rows)
    print(f"다른 소득 {who:6s}: 12칸 중 누진이 더 남김 {prog:2d},"
          f" 누진 세후 {lo:.3f}~{hi:.3f}")
reg = [v["after_tax_regressive"] for k, v in saved.items()
       if k.startswith("r0.044")]
print(f"체감 세후(실질 4.41%) {min(reg):.3f}~{max(reg):.3f}")
for income in (3000, 5000, 6000, 7350, 12000):
    print(f"월 과세 소득 R$ {income:6d}: 세금 R$ "
          f"{B.monthly_tax(income, table):8.2f}")
