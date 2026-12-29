"""95.5% 일시 인출을 표준 라이브러리로 다시 쓴다(입력은 가상)."""
from statistics import median

SHARE, W0, R_TECH = 0.955, 0.04, 0.048
YEARS = 46                       # 65~110세
q = [min(0.008 * 1.095 ** t, 1.0) for t in range(YEARS)]   # 가상 사망률
q[-1] = 1.0
S = [1.0]
for x in q:
    S.append(S[-1] * (1 - x))


def a(t):
    """t년째의 기시 연금현가(가상 생명표)."""
    return sum(S[k] / S[t] / (1 + R_TECH) ** (k - t)
               for k in range(t, YEARS))


def draw(g, rule):
    w, out = 1.0, []
    for t in range(YEARS):
        ct = w / a(t) if rule == "RP" else W0
        paid = min(ct, max(w, 0.0))
        out.append(paid)
        w = (w - paid) * g
    return out


G_SAFE, G_6040 = 1.01, 1.045     # 가상 실질 수익
rp = draw(G_SAFE, "RP")
w2 = draw(G_6040, "W2")
rp_hi = draw(G_6040, "RP")
lump = [SHARE * x + (1 - SHARE) * y for x, y in zip(w2, rp)]
print("나이  계획인출  4%고정  95.5%방식")
for age in (65, 75, 85, 95):
    t = age - 65
    print(f"{age:>3}  {rp[t]:8.2%} {w2[t]:7.2%} {lump[t]:9.2%}")
print("95.5% 방식 첫해 손계산:",
      f"{SHARE}*4.00% + {1 - SHARE:.3f}*{rp[0]:.2%} = {lump[0]:.2%}")
print("첫 10년 가운데값:", f"{median(lump[:10]):.2%}")
print("계획인출을 60/40에 두면 75세:", f"{rp_hi[10]:.2%}")
