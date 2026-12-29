"""The 95.5% lump-sum rule, standard library only (made-up inputs)."""
from statistics import median

SHARE, W0, R_TECH = 0.955, 0.04, 0.048
YEARS = 46                       # ages 65-110
q = [min(0.008 * 1.095 ** t, 1.0) for t in range(YEARS)]   # made-up mortality
q[-1] = 1.0
S = [1.0]
for x in q:
    S.append(S[-1] * (1 - x))


def a(t):
    """Annuity-due factor in year t (made-up life table)."""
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


G_SAFE, G_6040 = 1.01, 1.045     # made-up real returns
rp = draw(G_SAFE, "RP")
w2 = draw(G_6040, "W2")
rp_hi = draw(G_6040, "RP")
lump = [SHARE * x + (1 - SHARE) * y for x, y in zip(w2, rp)]
print("age  programmed  fixed4%  95.5%rule")
for age in (65, 75, 85, 95):
    t = age - 65
    print(f"{age:>3}  {rp[t]:10.2%} {w2[t]:8.2%} {lump[t]:10.2%}")
print("95.5% rule, year 1 by hand:",
      f"{SHARE}*4.00% + {1 - SHARE:.3f}*{rp[0]:.2%} = {lump[0]:.2%}")
print("median, first 10 years:", f"{median(lump[:10]):.2%}")
print("programmed withdrawal held in 60/40, age 75:", f"{rp_hi[10]:.2%}")
