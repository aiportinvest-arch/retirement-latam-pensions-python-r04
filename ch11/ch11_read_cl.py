"""칠레 q1 결과를 읽고, 기본 칸을 연구 코드로 다시 계산해 대조한다."""
import json
import os
import sys
from pathlib import Path

root = os.environ.get("AIPORT_ROOT")
if not root:
    print("연구 코드가 없으면 ch11/out/ 출력을 읽는다")
    sys.exit(2)
B = Path(root) / "book_latam"
sys.path.insert(0, str(B / "experiments"))
import latam as L  # noqa: E402  (engine 보다 먼저)
import engine as E  # noqa: E402
import mortality as M  # noqa: E402
import q1_rp_rv as Q1  # noqa: E402

res = json.loads((B / "results/cl/q1/results.json").read_text("utf-8"))
C = res["cells"]
print("r_real %.4f  months %d" % (res["r_real_base"],
                                  res["sample"]["months"]))

# 1) 기본 칸을 다시 계산한다(파일은 쓰지 않는다)
mort = M.base_table("cl")
r0 = Q1.r_real_base("cl")
S = E.survival(mort["q"]["u"], 65)
g, _ = Q1.growth(L.build_sample("cl"), L.SEEDS["cl"], 65,
                 L.POST_EQUITY["cl"])
now = Q1.run_cell(g, S, mort["q"]["u"], 65, r0, 0.05)
old = C["base_local"]
print("price now %.4f  file %.4f" % (now["rv_price"], old["rv_price"]))
for k in ("RP", "RV", "MIX", "W2"):
    a, b = now["rules"][k], old["rules"][k]
    print("%-4s CE %.3f%%  p_min %.3f  max|d| %.1e" % (
        k, a["ce"] * 100, a["p_min"],
        max(abs(a["ce"] - b["ce"]), abs(a["p_min"] - b["p_min"]))))

# 2) 저장된 칸에서 판정을 다시 조립한다
for k in ("RV", "MIX", "W2"):
    base = L.combine(C["base_local"]["vs_RP"][k]["verdict"],
                     C["base_usd"]["vs_RP"][k]["verdict"])
    sens = {}
    for nm in C:
        if nm.startswith(("base_", "age60", "pub", "roldrule")):
            continue
        if not nm.endswith("_local"):
            continue
        other = nm.replace("_local", "_usd")
        loc = C[nm]["vs_RP"][k]["verdict"]
        usd = C[other if other in C else "base_usd"]["vs_RP"][k]["verdict"]
        sens[nm] = L.combine(loc, usd)
    got = L.downgrade(base, list(sens.values()))
    flips = [n for n, v in sens.items() if v != base]
    same = got == res["verdicts_vs_RP"][k]
    print("%-4s %s | flips %s | 일치 %s" % (k, got["label"], flips, same))
