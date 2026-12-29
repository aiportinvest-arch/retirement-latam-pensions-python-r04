"""4장 (b) 네 나라 표본을 연구 코드로 만들고 저장된 점검표와 맞춘다."""
import json
import os
import sys
from pathlib import Path

root = os.environ.get("AIPORT_ROOT")
if not root:
    print("연구 코드가 없으면 ch04/out/ 출력을 읽는다")
    sys.exit(2)
B = Path(root) / "book_latam"
sys.path.insert(0, str(B / "experiments"))
import latam as L            # noqa: E402
import samples_v2 as SV      # noqa: E402

chk = json.loads((B / "results" / "sample_check.json")
                 .read_text(encoding="utf-8"))
cols = ["US_EQ", "KR_EQ", "KR_BOND", "CASH", "CPI"]
for c in ("cl", "mx", "pe", "co"):
    df = L.build_sample(c) if c in ("cl", "mx") else SV.build_sample_v2(c)
    g = (1 + df[cols]).prod() ** (12 / len(df)) - 1
    print(f"{c} {len(df)}개월 배당 {df.attrs['d']:.1%}")
    for k in cols:
        line = f"  {k:<8}명목 {g[k]:7.2%}"
        if k != "CPI":
            line += f"  실질 {(1 + g[k]) / (1 + g['CPI']) - 1:7.2%}"
        if c in chk:
            d = abs(g[k] - chk[c]["stats"][k]["cagr"])
            line += f"  점검표 차이 {d:.1e}"
        print(line)

lo = L.build_sample("cl", d=0.015)
hi = L.build_sample("cl", d=0.045)
gap = (hi["KR_EQ"] - lo["KR_EQ"]).mean()
print(f"\n배당 가정 3%p 차이 = 월 {gap:.4%} (= 3% / 12)")
