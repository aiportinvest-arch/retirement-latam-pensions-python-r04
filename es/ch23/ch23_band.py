# Límites de gasto del 10% sobre una serie ficticia de rendimientos
RETURNS = [0.08, -0.22, -0.05, 0.12, 0.18, 0.15, 0.20, -0.02, 0.03, 0.05]
START, STEP, R = 0.0607, 0.10, 0.0278       # tasa inicial, paso, descuento


def factor(years_left):
    """Valor presente de 1 al año, sin mortalidad (simplificado)"""
    return sum((1 + R) ** -k for k in range(years_left))


HORIZON = 30
bal, pay, floor = 1.0, START, 0.0
base_ratio = 1.0 / (START * factor(HORIZON))
print("año saldo  razón pago    piso    evento")
for t, ret in enumerate(RETURNS):
    note = ""
    if t:
        ratio = bal / (pay * factor(HORIZON - t)) / base_ratio
        new = pay
        if ratio < 0.8:
            new, note = pay * (1 - STEP), "baja"
        elif ratio > 1.2:
            new, note = pay * (1 + STEP), "sube"
        if new < floor:
            new, note = floor, "piso"
        pay = new
    else:
        ratio = 1.0
    floor = max(floor, (1 - STEP) * pay)
    paid = min(pay, max(bal, 0.0))
    print(f"{t + 1:2d}  {bal:.3f}  {ratio:.2f}  {paid:.4f}  "
          f"{floor:.4f}  {note}")
    bal = (bal - paid) * (1 + ret)
