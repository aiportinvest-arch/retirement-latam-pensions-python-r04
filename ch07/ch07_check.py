"""네 나라의 실질 이율과 종신연금 값을 다시 계산해 결과 파일과 맞춘다."""
import json
import os
import sys
from pathlib import Path

root = os.environ.get("AIPORT_ROOT")
if not root:
    print("연구 코드가 없으면 ch07/out/ 출력을 읽는다")
    sys.exit(2)
sys.path.insert(0, str(Path(root) / "book_latam" / "experiments"))
import latam as L  # noqa: E402  (엔진보다 먼저)
import engine as E  # noqa: E402
import mortality as M  # noqa: E402
import q1_rp_rv as Q1  # noqa: E402
import samples_v2 as SV  # noqa: E402

RES = L.LATAM / "results"
FILES = {"cl": RES / "cl" / "q1" / "results.json",
         "mx": RES / "mx" / "q1" / "results.json",
         "pe": RES / "v2" / "pe" / "q1.json",
         "co": RES / "v2" / "co" / "q1.json"}


def price(q, r: float, load: float = 0.05, s: float = 1.0) -> float:
    S = E.survival(M.scaled(q, s), 65)
    return L.adue(S, 0, r) * (1 + load)


print(f"{'나라':4} {'r_real':>7} {'공정 a':>7} {'값':>7} {'파일':>7}"
      f" {'연 지급':>7}")
for c, f in FILES.items():
    d = json.loads(f.read_text(encoding="utf-8"))
    r = Q1.r_real_base(c) if c in ("cl", "mx") else SV.r_real_sealed(c)
    assert abs(r - d["r_real_base"]) < 5e-5
    q = M.base_table(c)["q"]["u"]
    p = price(q, r)
    ref = d["cells"]["base_local"]["rv_price"]
    assert abs(p - ref) < 1e-9, (c, p, ref)
    print(f"{c:4} {r * 100:6.3f}% {p / 1.05:7.3f} {p:7.3f} {ref:7.3f}"
          f" {100 / p:6.2f}%")

print("\n선택 효과 s (칠레, 값과 연 지급)")
q = M.base_table("cl")["q"]["u"]
r = Q1.r_real_base("cl")
for s in (1.00, 0.85, 0.70):
    p = price(q, r, s=s)
    print(f"  s={s:.2f}  값 {p:6.3f}  지급 {100 / p:5.2f}%")

post = json.loads((RES / "posthoc" / "results.json").read_text("utf-8"))
print("\n두 번째 잣대(사후): 평생 가운데값이 같아지는 MW")
for c in ("cl", "mx"):
    b = post["mw_median_income_breakeven"][c]
    mw = b["rp_p50"] * b["fair_annuity_factor"]
    print(f"  {c}: RP p50 {b['rp_p50'] * 100:.2f}% x 공정 a "
          f"{b['fair_annuity_factor']:.2f} = {mw:.3f}")
