"""Acumulación: ruta por defecto y 60/40 (rendimientos ficticios)."""
R_EQ, R_BOND, R_CASH = 0.06, 0.02, 0.00      # rendimientos reales ficticios


def default_equity(age, scale=1.0):
    if age >= 65:
        return None                          # fondo de mercado de dinero
    return (0.10 if age >= 60 else 0.45) * scale


def yearly_return(e):
    if e is None:
        return R_CASH
    return e * R_EQ + (1 - e) * R_BOND


def accumulate(path):
    b = 0.0
    for age in range(25, 65):
        b = (b + 1.0) * (1 + yearly_return(path(age)))
    return b


six = accumulate(lambda a: 0.60)
full = accumulate(default_equity)
short = accumulate(lambda a: default_equity(a, 0.75))
print("Saldo a los 65 (veces el aporte anual)")
print(f"  60/40 fija          {six:7.1f}")
print(f"  ruta por defecto    {full:7.1f}  ({full / six - 1:+.1%})")
print(f"  75% de los límites  {short:7.1f}  ({short / six - 1:+.1%})")
print("\nedad  acciones en la ruta  60/40")
for age in (25, 45, 59, 60, 64, 65):
    e = default_equity(age)
    text = "efectivo" if e is None else f"{e:.0%}"
    print(f"{age:>4}  {text:>19}  {0.6:>5.0%}")
