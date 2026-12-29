# 멕시코 인출 판정의 스트레스 칸을 연구 코드 함수로 다시 계산해 대조한다
import json
import os
import sys
from pathlib import Path

root = os.environ.get("AIPORT_ROOT")
if not root:
    print("연구 코드가 없으면 ch22/out/ 출력을 읽는다")
    sys.exit(2)
exp = Path(root) / "book_latam" / "experiments"
sys.path.insert(0, str(exp))

import numpy as np                     # noqa: E402
import latam as L                      # noqa: E402  (engine 보다 먼저)
import engine as E                     # noqa: E402
import q5_stress as Q5                 # noqa: E402

saved = json.loads((exp.parent / "results" / "q5" / "results.json")
                   .read_text(encoding="utf-8"))["q1"]["mx"]
now = Q5.q1_stress("mx")               # 파일을 쓰지 않는 함수
worst = 0.0
for tag in ("inflation", "fx"):
    for k in ("RV", "MIX", "W2"):
        a, b = now[tag][k], saved[tag][k]
        gap = max(abs(x - y) for x, y in zip(a["ci95"], b["ci95"]))
        worst = max(worst, gap)
        lo, hi = a["ci95"]
        print(f"{tag:9s} {k:3s} {lo:+.4f}~{hi:+.4f} {a['verdict']}")
print(f"저장된 구간과의 최대 차이 {worst:.1e}")

# 부분집합이 어떤 경로인지: 은퇴 첫 10년의 누적 물가와 페소 하락
rows = L.build_sample("mx")
Y = E.MAX_AGE - 65 + 1
p, fx, _ = L.make_paths_x(rows, 10000, E.PRE_YEARS + Y, L.SEEDS["mx"])
a, b = E.PRE_YEARS, E.PRE_YEARS + 10
for name, x in (("누적 물가", p.cpi_gross), ("달러/페소 가치", fx)):
    c = np.prod(x[:, a:b], axis=1)
    q = np.percentile(c, [50, 90, 100])
    print(f"{name}(10년 배수): 가운데 {q[0]:.2f} 90% {q[1]:.2f} 최대 {q[2]:.2f}")
