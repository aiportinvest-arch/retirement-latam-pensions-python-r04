# 같은 시드, 다른 호출 순서, 명세 해시 (표준 라이브러리, 가상 입력)
import hashlib
import json
import random


def block_index(seed, months, length=48, mean_block=12, order="jump_first"):
    rng = random.Random(seed)
    idx = [rng.randrange(length)]
    for _ in range(months - 1):
        if order == "jump_first":          # 먼저 뛸지 정하고, 뛸 곳을 뽑는다
            jump = rng.random() < 1 / mean_block
            new = rng.randrange(length)
        else:                              # 뽑는 순서만 바꾼 경우
            new = rng.randrange(length)
            jump = rng.random() < 1 / mean_block
        idx.append(new if jump else (idx[-1] + 1) % length)
    return idx


a = block_index(20260930, 24)
b = block_index(20260930, 24)
c = block_index(20260930, 24, order="draw_first")
d = block_index(20260931, 24)
print("같은 시드 두 번       :", "같다" if a == b else "다르다")
print("같은 시드, 순서만 바꿈:", "같다" if a == c else "다르다")
print("시드를 1 늘림         :", "같다" if a == d else "다르다")
print("첫 8개 달:", a[:8])


def spec_hash(spec):
    blob = json.dumps(spec, sort_keys=True, ensure_ascii=False)
    return hashlib.sha256(blob.encode()).hexdigest()[:16]


spec = {"paths": 10000, "gamma": 3.12, "rules": ["RP", "RV"]}
same = {"rules": ["RP", "RV"], "gamma": 3.12, "paths": 10000}
moved = dict(spec, gamma=3.2)
print("명세 해시      :", spec_hash(spec))
print("열쇠 순서 바꿈 :", spec_hash(same))
print("값 하나 바꿈   :", spec_hash(moved))
