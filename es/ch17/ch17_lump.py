"""Retiro del 95.5% con la biblioteca estándar (datos ficticios)."""
from statistics import median

SHARE, W0, R_TECH = 0.955, 0.04, 0.048
YEARS = 46                       # de 65 a 110 años
q = [min(0.008 * 1.095 ** t, 1.0) for t in range(YEARS)] # mortalidad ficticia
q[-1] = 1.0
S = [1.0]
for x in q:
    S.append(S[-1] * (1 - x))


def a(t):
    """Valor de la anualidad anticipada en el año t."""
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


G_SAFE, G_6040 = 1.01, 1.045     # rendimientos reales ficticios
rp = draw(G_SAFE, "RP")
w2 = draw(G_6040, "W2")
rp_hi = draw(G_6040, "RP")
lump = [SHARE * x + (1 - SHARE) * y for x, y in zip(w2, rp)]
print("edad  programado  fijo 4%  modo 95.5%")
for age in (65, 75, 85, 95):
    t = age - 65
    print(f"{age:>4}  {rp[t]:10.2%}  {w2[t]:7.2%}  {lump[t]:10.2%}")
print("95.5%, primer año a mano:",
      f"{SHARE}*4.00% + {1 - SHARE:.3f}*{rp[0]:.2%} = {lump[0]:.2%}")
print("Mediana de los 10 primeros años:", f"{median(lump[:10]):.2%}")
print("Retiro programado en 60/40, a los 75:", f"{rp_hi[10]:.2%}")
