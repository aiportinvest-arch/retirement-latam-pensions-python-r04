"""Las dos lecturas de la ruta por defecto de Colombia."""
FUND = {"cons": 0.20, "mod": 0.45, "riesgo": 0.70}


def glide(age, start, frm, to):
    k = min(max(age - start + 1, 0), 5)  # 20 pts al año, 5 veces
    return frm + (to - frm) * k / 5


def path(age, kind="a", scale=1.0):
    c, m, h = (FUND[k] * scale for k in ("cons", "mod", "riesgo"))
    if kind == "b" and age < 57:
        return h if age < 47 else glide(age, 47, h, m)
    return m if age < 57 else glide(age, 57, m, c)


print("edad   (a)    (b)   60/40")
for age in (30, 46, 47, 49, 51, 56, 57, 59, 61, 65):
    print(f"{age:>4} {path(age):5.0%}  {path(age, 'b'):5.0%}   60%")
for kind in "ab":
    years = range(25, 65)
    avg = sum(path(a, kind) for a in years) / 40
    print(f"Lectura ({kind}), peso medio en acciones 25-64: {avg:.1%}")


def balance(weight, r_eq=0.06, r_bond=0.025):
    """40 años de aportes según el peso por edad (ficticio)."""
    b = 0.0
    for age in range(25, 65):
        e = weight(age)
        b = (b + 1.0) * (1 + e * r_eq + (1 - e) * r_bond)
    return b


six = balance(lambda a: 0.60)
print("\nSaldo a los 65 (veces el aporte, rend. ficticios)")
print(f"  60/40      {six:6.1f}")
for kind in "ab":
    v = balance(lambda a: path(a, kind))
    print(f"  lectura {kind}  {v:6.1f}  ({v / six - 1:+.1%})")
