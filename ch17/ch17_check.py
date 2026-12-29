"""results/v2/pe/q1.json 과 연구 코드 run_cell 로 책의 숫자를 대조한다."""
import json
import os
import sys
from pathlib import Path

ROOT = os.environ.get("AIPORT_ROOT")
if not ROOT:
    print("연구 코드가 없으면 ch17/out/ 출력을 읽는다")
    sys.exit(2)
ROOT = Path(ROOT)
sys.path.insert(0, str(ROOT / "book_latam" / "experiments"))
import latam as L  # noqa: E402  (engine 보다 먼저)
import engine as E  # noqa: E402
import samples_v2 as SV  # noqa: E402
import v2_q1 as Q  # noqa: E402

res = ROOT / "book_latam" / "results" / "v2" / "pe" / "q1.json"
saved = json.loads(res.read_text(encoding="utf-8"))
base = saved["cells"]["base_local"]
print("종신연금 지급률:", f"{1 / base['rv_price']:.2%}")
rows = SV.build_sample_v2("pe")
r0 = SV.r_real_sealed("pe")
mort = Q.M.base_table("pe")
cell = Q.run_cell("pe", rows, SV.SEEDS["pe"], mort, r=r0,
                  load=0.05, s=1.0)
print("규칙   CE(저장)  CE(재계산)  p_min")
for k, m in base["rules"].items():
    again = cell["rules"][k]["ce"]
    print(f"{k:<5} {m['ce']:8.3%} {again:9.3%} {m['p_min']:7.1%}")
c65 = base["curves"]["LUMP"]["50"][0]
rp65 = base["curves"]["RP"]["50"][0]
print("95.5% 방식 65세:", f"{c65:.2%} =",
      f"0.955*4% + 0.045*{rp65:.2%} = {0.955 * 0.04 + 0.045 * rp65:.2%}")
loc = base["vs_RP"]
usd = saved["cells"]["base_usd"]["vs_RP"]
for k in loc:
    j = L.combine(loc[k]["verdict"], usd[k]["verdict"])
    flips = []
    for nm, c in saved["cells"].items():
        if nm.startswith("base_") or nm.endswith("_rep"):
            continue
        if not nm.endswith("_local"):
            continue
        other = saved["cells"].get(nm.replace("_local", "_usd"),
                                   saved["cells"]["base_usd"])
        v = L.combine(c["vs_RP"][k]["verdict"],
                      other["vs_RP"][k]["verdict"])
        if v != j:
            flips.append(nm.replace("_local", ""))
    print(f"{k:<5} 판정={j}; 뒤집힌 칸={flips or '없음'}")


def yearly(x):
    return (1 + x).prod() ** (12 / len(x)) - 1


print("\n연 실질 수익(%s)" % "미국주식·현지주식·10년채·단기")
for name, smp in (("페루", rows), ("미국 장기", E.load_samples()["usd"])):
    inf = yearly(smp["CPI"])
    vals = [(1 + yearly(smp[k])) / (1 + inf) - 1
            for k in ("US_EQ", "KR_EQ", "KR_BOND", "CASH")]
    print(f"  {name}: " + " ".join(f"{v:+.1%}" for v in vals))
f1 = saved["cells"]["fund1_local_rep"]["rules"]["RP"]
print(f"은퇴 뒤 펀드 1: 계획인출 CE {f1['ce']:.2%}"
      f" p_min {f1['p_min']:.0%}")
