"""Cap. 5 (a) Bootstrap estacionario por bloques con la biblioteca
estándar. Los datos son inventados."""
import random


def stationary_idx(T: int, months: int, mean_block: float,
                   rng: random.Random) -> list:
    idx = [rng.randrange(T)]
    for _ in range(1, months):
        if rng.random() < 1.0 / mean_block:
            idx.append(rng.randrange(T))        # empieza un bloque nuevo
        else:
            idx.append((idx[-1] + 1) % T)       # sigue (y da la vuelta)
    return idx


def block_lengths(idx: list, T: int) -> list:
    out, n = [], 1
    for a, b in zip(idx, idx[1:]):
        if b == (a + 1) % T:
            n += 1
        else:
            out.append(n)
            n = 1
    return out + [n]


rng = random.Random(20260930)
T = 264
idx = stationary_idx(T, 36, 12, rng)
print("una trayectoria de 36 meses:")
print(idx[:18])
print(idx[18:])
long = stationary_idx(T, 120_000, 12, random.Random(1))
L = block_lengths(long, T)
print(f"bloques {len(L)}, largo medio {sum(L) / len(L):.2f} meses")
for k in (1, 6, 12, 24):
    share = sum(x >= k for x in L) / len(L)
    print(f"largo >= {k:>2} meses {share:.3f}  "
          f"teoría {(1 - 1 / 12) ** (k - 1):.3f}")
again = stationary_idx(T, 36, 12, random.Random(20260930))
print("misma semilla, misma trayectoria:", again == idx)
