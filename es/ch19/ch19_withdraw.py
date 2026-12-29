"""Costo del retiro anticipado a mano (ficticio, 40 años)."""


def growth(age):
    """Rendimiento real ficticio a esa edad (forma de la ruta)."""
    return 0.045 if age < 60 else 0.02


def balance(takes):
    b = 0.0
    for age in range(25, 65):
        b *= 1 - takes.get(age, 0.0)       # retiro antes del aporte
        b = (b + 1.0) * (1 + growth(age))
    return b


def before(age):
    """Saldo a la edad age (justo antes del retiro)."""
    b = 0.0
    for a in range(25, age):
        b = (b + 1.0) * (1 + growth(a))
    return b


def future_share(age):
    """Parte del saldo a los 65 que creció del saldo a la edad age."""
    grow = 1.0
    for a in range(age, 65):
        grow *= 1 + growth(a)
    return before(age) * grow / balance({})


print("edad  parte del saldo  10%  25%  50%")
for age in (30, 40, 50):
    share = future_share(age)
    row = [balance({age: f}) / balance({}) - 1 for f in (0.1, 0.25, 0.5)]
    print(f"{age:>4}  {share:15.1%}  " +
          "  ".join(f"{x:+.1%}" for x in row))
split = {50: 0.5 / 3, 51: 0.5 / 3, 52: 0.5 / 3}
print("50% a los 50 en tres partes:",
      f"{balance(split) / balance({}) - 1:+.1%}")
