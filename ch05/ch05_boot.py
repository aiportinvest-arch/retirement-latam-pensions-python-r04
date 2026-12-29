"""5장 (a) 정상 블록 부트스트랩을 표준 라이브러리로. 자료는 가상이다."""
import random


def stationary_idx(T: int, months: int, mean_block: float,
                   rng: random.Random) -> list:
    idx = [rng.randrange(T)]
    for _ in range(1, months):
        if rng.random() < 1.0 / mean_block:
            idx.append(rng.randrange(T))        # 새 조각의 시작
        else:
            idx.append((idx[-1] + 1) % T)       # 이어 가기(끝이면 처음)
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
print("36개월 한 경로:", idx[:18])
print("             ", idx[18:])
long = stationary_idx(T, 120_000, 12, random.Random(1))
L = block_lengths(long, T)
print(f"조각 수 {len(L)}, 평균 길이 {sum(L) / len(L):.2f}개월")
for k in (1, 6, 12, 24):
    share = sum(x >= k for x in L) / len(L)
    print(f"길이 {k:>2}개월 이상 {share:.3f}  이론 {(1 - 1 / 12) ** (k - 1):.3f}")
again = stationary_idx(T, 36, 12, random.Random(20260930))
print("같은 시드면 같은 경로:", again == idx)
