"""저장된 칸 결과에서 네 나라의 인출 판정을 다시 조립해 파일과 맞춘다."""
import json
import os
import sys
from pathlib import Path

import numpy as np

root = os.environ.get("AIPORT_ROOT")
if not root:
    print("연구 코드가 없으면 ch10/out/ 출력을 읽는다")
    sys.exit(2)
sys.path.insert(0, str(Path(root) / "book_latam" / "experiments"))
import latam as L  # noqa: E402

RES = L.LATAM / "results"
FILES = {"cl": RES / "cl" / "q1" / "results.json",
         "mx": RES / "mx" / "q1" / "results.json",
         "pe": RES / "v2" / "pe" / "q1.json",
         "co": RES / "v2" / "co" / "q1.json"}


def rebuild(C: dict, k: str) -> dict:
    v = lambda n: C[n]["vs_RP"][k]["verdict"]  # noqa: E731
    base = L.combine(v("base_local"), v("base_usd"))
    sens = []
    for n in C:
        skip = ("base_", "age60", "pub", "roldrule")
        if n.startswith(skip) or n.endswith("_rep") or "_local" not in n:
            continue
        other = n.replace("_local", "_usd")
        sens.append(L.combine(v(n), v(other if other in C else "base_usd")))
    return L.downgrade(base, sens) | {"cells": len(sens)}


for c, f in FILES.items():
    d = json.loads(f.read_text(encoding="utf-8"))
    for k, ref in d["verdicts_vs_RP"].items():
        got = rebuild(d["cells"], k)
        ok = got["label"] == ref["label"]
        print(f"{c} {k:4} 칸 {got['cells']:2} {got['label']:30}"
              f" {'일치' if ok else '다름'}")

d = json.loads(FILES["pe"].read_text(encoding="utf-8"))
x = d["cells"]["base_local"]["vs_RP"]["W2"]
b = np.array(x["batch_diffs"])
h = 2.093024 * b.std(ddof=1) / np.sqrt(len(b))
print(f"\n페루 W2 묶음 {len(b)}개: 평균 {b.mean() * 100:.4f}%p, 반폭 "
      f"{h * 100:.4f}%p")
print("다시 만든 구간", [round(float(b.mean() + s * h) * 100, 4) for s in (-1, 1)])
print("파일의 구간  ", [round(v * 100, 4) for v in x["ci95"]])
print("전체 경로 점추정", round(x["diff"] * 100, 4), "%p")
chk = json.loads((RES / "v2" / "synthetic_check.json").read_text("utf-8"))
print("\n합성 자료 시험:", "PASS" if chk["pass"] else "FAIL",
      "| 같은 분포 20번 중 구분 안 됨",
      chk["a_null_not_distinguishable_of_20"])
