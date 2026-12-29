# Primero en entrar, primero en salir, y dos tablas (datos ficticios)
CONTRIB, R, YEARS = 100.0, 0.05, 4        # 100 al año, 5%, 4 años
TABLE = [(2, 0.35), (4, 0.30), (6, 0.25), (99, 0.20)]   # (hasta años, tasa)
FLAT_MONTHLY = 0.275                       # tasa marginal ficticia


def rate(held):
    return next(r for limit, r in TABLE if held <= limit)


lots = []                                  # [antigüedad, aporte, valor]
for k in range(YEARS):
    age = YEARS - k
    lots.append([age, CONTRIB, CONTRIB * (1 + R) ** age])
total = sum(x[2] for x in lots)
need = total / 2                           # se retira la mitad de una vez
reg_tax = gain = 0.0
print("lote años retiro gananc. tasa  imp.")
for i, (age, basis, value) in enumerate(lots, 1):
    take = min(need, value)
    if take <= 0:
        continue
    part = take * (1 - basis / value)      # parte de ganancia
    reg_tax += part * rate(age)
    gain += part
    need -= take
    print(f"{i:2d}  {age:3d}a  {take:7.2f} {part:6.2f}  {rate(age):.0%} "
          f"{part * rate(age):5.2f}")
out = total / 2
print(f"Retiro {out:.2f}, ganancia {gain:.2f} "
      "(el aporte no paga impuesto)")
print(f"Regresiva: neto {1 - reg_tax / out:.3f}")
print(f"Progresiva (tasa {FLAT_MONTHLY:.1%}): neto "
      f"{1 - gain * FLAT_MONTHLY / out:.3f}")
