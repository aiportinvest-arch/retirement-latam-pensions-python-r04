# Misma semilla, otro orden de llamadas y hash (datos ficticios)
import hashlib
import json
import random


def block_index(seed, months, length=48, mean_block=12, order="jump_first"):
    rng = random.Random(seed)
    idx = [rng.randrange(length)]
    for _ in range(months - 1):
        if order == "jump_first":          # decide el salto, luego el mes
            jump = rng.random() < 1 / mean_block
            new = rng.randrange(length)
        else:                              # solo cambia el orden
            new = rng.randrange(length)
            jump = rng.random() < 1 / mean_block
        idx.append(new if jump else (idx[-1] + 1) % length)
    return idx


a = block_index(20260930, 24)
b = block_index(20260930, 24)
c = block_index(20260930, 24, order="draw_first")
d = block_index(20260931, 24)
print("Misma semilla dos veces :", "igual" if a == b else "distinto")
print("Misma semilla, otro orden:", "igual" if a == c else "distinto")
print("Semilla más 1            :", "igual" if a == d else "distinto")
print("Primeros 8 meses:", a[:8])


def spec_hash(spec):
    blob = json.dumps(spec, sort_keys=True, ensure_ascii=False)
    return hashlib.sha256(blob.encode()).hexdigest()[:16]


spec = {"paths": 10000, "gamma": 3.12, "rules": ["RP", "RV"]}
same = {"rules": ["RP", "RV"], "gamma": 3.12, "paths": 10000}
moved = dict(spec, gamma=3.2)
print("Hash de la especificación:", spec_hash(spec))
print("Claves en otro orden     :", spec_hash(same))
print("Un valor cambiado        :", spec_hash(moved))
