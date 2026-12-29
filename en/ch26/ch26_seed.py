# Same seed, other call order, spec hash (made-up data)
import hashlib
import json
import random


def block_index(seed, months, length=48, mean_block=12, order="jump_first"):
    rng = random.Random(seed)
    idx = [rng.randrange(length)]
    for _ in range(months - 1):
        if order == "jump_first":          # decide to jump, then where
            jump = rng.random() < 1 / mean_block
            new = rng.randrange(length)
        else:                              # only the draw order differs
            new = rng.randrange(length)
            jump = rng.random() < 1 / mean_block
        idx.append(new if jump else (idx[-1] + 1) % length)
    return idx


a = block_index(20260930, 24)
b = block_index(20260930, 24)
c = block_index(20260930, 24, order="draw_first")
d = block_index(20260931, 24)
print("same seed twice        :", "same" if a == b else "different")
print("same seed, order swapped:", "same" if a == c else "different")
print("seed raised by 1       :", "same" if a == d else "different")
print("first 8 months:", a[:8])


def spec_hash(spec):
    blob = json.dumps(spec, sort_keys=True, ensure_ascii=False)
    return hashlib.sha256(blob.encode()).hexdigest()[:16]


spec = {"paths": 10000, "gamma": 3.12, "rules": ["RP", "RV"]}
same = {"rules": ["RP", "RV"], "gamma": 3.12, "paths": 10000}
moved = dict(spec, gamma=3.2)
print("spec hash          :", spec_hash(spec))
print("key order changed  :", spec_hash(same))
print("one value changed  :", spec_hash(moved))
