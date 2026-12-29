"""q4 결과를 읽고, A·B 경로를 연구 코드로 다시 만든다."""
import json
import os
import sys
from pathlib import Path

import numpy as np

ROOT = os.environ.get("AIPORT_ROOT")
if not ROOT:
    print("연구 코드가 없으면 ch21/out/ 출력을 읽는다")
    sys.exit(2)
ROOT = Path(ROOT)
sys.path.insert(0, str(ROOT / "book_latam" / "experiments"))
import latam as L  # noqa: E402
import engine as E  # noqa: E402
import mortality as M  # noqa: E402
import q4_binational as Q  # noqa: E402

f = ROOT / "book_latam" / "results" / "us_mx" / "q4" / "results.json"
d = json.loads(f.read_text(encoding="utf-8"))
print("표본", d["sample"]["from"], d["sample"]["to"],
      d["sample"]["months"], "개월")
for name, cell in d["cells"].items():
    for k, m in cell["metrics"].items():
        print(f"{name} {k}: CE {m['ce']:.3f} p_min {m['p_min']:.3f}"
              f" 소득 p50 {m['withdraw_real']['p50']:.3f}")
df = Q.rows_joint()
Y = E.MAX_AGE - Q.AGE0 + 1
P = Q.draw_joint(df, Y, L.SEEDS["us_mx"])
# SSA 표 대신 멕시코 표로 바꿔 넣는다(C 의 지급액만 영향)
S = E.survival(M.base_table("mx")["q"]["u"], Q.AGE0)
sim = Q.simulate(P, S, 2.0, d["r_tech_mx"])
for k in "AB":
    med = np.median(sim[k], axis=0)
    low = [62 + i for i in range(34) if med[i] < 0.5]
    span = f"{low[0]}~{low[-1]}세" if low else "없음"
    print(f"{k} 가운데값: 62세 {med[0]:.3f} 68세 {med[6]:.3f}"
          f" 75세 {med[13]:.3f} 0.5미만 {span}")
for bal in (2.0, 5.0):
    b = Q.simulate(P, S, bal, d["r_tech_mx"])["B"]
    short = np.mean((b[:, :8] < 0.5).any(axis=1))
    print(f"잔고 {bal:.0f} B: 62~69세에 0.5 를 밑돈 경로 {short:.1%}")
