# 봉인, 자료 지문, 칠레 기본 칸 재계산을 차례로 확인한다 (파일을 쓰지 않는다)
import hashlib
import json
import os
import sys
import time
from pathlib import Path

root = os.environ.get("AIPORT_ROOT")
if not root:
    print("연구 코드가 없으면 ch26/out/ 출력을 읽는다")
    sys.exit(2)
B = Path(root) / "book_latam"
sys.path.insert(0, str(B / "experiments"))
import latam as L                      # noqa: E402  (engine 보다 먼저)
import engine as E                     # noqa: E402
import mortality as M                  # noqa: E402
import q1_rp_rv as Q1                  # noqa: E402


def load(p):
    return json.loads(p.read_text(encoding="utf-8"))


reg = {json.loads(x)["hash"] for x in
       L.REGISTRY.read_text(encoding="utf-8").splitlines() if x}
specs = [p for p in sorted((B / "specs").rglob("*.json"))
         if p.stem != "p4_draft"]
missing = [p.name for p in specs if L.spec_hash(load(p)) not in reg]
print(f"1) 명세 {len(specs)}개, 등록부에 없는 것 {len(missing)}개",
      " ".join(missing))

prov = load(L.PROVENANCE)
ok = bad = absent = 0
for v in prov.values():
    f = B / v["file"]
    if not f.exists():
        absent += 1
    elif hashlib.sha256(f.read_bytes()).hexdigest() == v["sha256"]:
        ok += 1
    else:
        bad += 1
print(f"2) 자료 {len(prov)}개: 지문 일치 {ok}, 불일치 {bad}, "
      f"묶음에 없음 {absent}")

t0 = time.time()
saved = load(B / "results" / "cl" / "q1" / "results.json")
pr = load(B / "specs" / "q1.json")["pricing"]
rows = L.build_sample("cl")
mort = M.base_table("cl")
S = E.survival(mort["q"]["u"], 65)


def cell(seed):
    g, _ = Q1.growth(rows, seed, 65, L.POST_EQUITY["cl"])
    return Q1.run_cell(g, S, M.scaled(mort["q"]["u"], pr["selection_s"]["base"]),
                       65, Q1.r_real_base("cl"), pr["load"]["base"])


now, old = cell(L.SEEDS["cl"]), saved["cells"]["base_local"]
gap = max(abs(now["rules"][k]["ce"] - old["rules"][k]["ce"])
          for k in Q1.RULES)
print(f"3) 같은 시드: CE 최대 차이 {gap:.1e}")
other = cell(L.SEEDS["cl"] + 1)
for k in ("RV", "MIX", "W2"):
    a, b = old["vs_RP"][k], other["vs_RP"][k]
    print(f"   {k:3s} 저장 {a['diff'] * 100:+.3f}%p, 다른 시드 "
          f"{b['diff'] * 100:+.3f}%p, {b['verdict']}")
print(f"4) 걸린 시간 약 {round((time.time() - t0) / 10) * 10:.0f}초"
      " (10초 단위)")
