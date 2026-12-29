"""Cap. 4 (a) Rehace a mano los bloques de rendimiento en moneda
local. Los números son inventados."""


def par_bond(y_prev: float, y_now: float) -> float:
    """Valora, un mes después, un bono a la par a 10 años comprado con
    la tasa del mes anterior como cupón."""
    n = 2 * (10 - 1 / 12)
    disc = (1 + y_now / 2) ** (-n)
    price = y_prev / y_now * (1 - disc) + disc
    return price - 1 + y_prev / 12


def us_in_local(us_usd: float, fx_change: float) -> float:
    return (1 + us_usd) * (1 + fx_change) - 1


def local_equity(index_change: float, dividend: float) -> float:
    return index_change + dividend / 12


def real(nominal: float, cpi: float) -> float:
    return (1 + nominal) / (1 + cpi) - 1


for y_now in (0.050, 0.060, 0.070):
    print(f"tasa 6.0% -> {y_now:.1%}: bono {par_bond(0.060, y_now):+.4%}")
month = {
    "US_EQ": us_in_local(0.020, -0.015),
    "KR_EQ": local_equity(0.012, 0.030),
    "KR_BOND": par_bond(0.060, 0.059),
    "CASH": 0.055 / 12,
}
cpi = 0.004
for k, v in month.items():
    print(f"{k:<8}nominal {v:+.4%}  real {real(v, cpi):+.4%}")
w = {"US_EQ": 0.10, "KR_EQ": 0.10, "KR_BOND": 0.80, "CASH": 0.0}
p = sum(w[k] * month[k] for k in w)
print(f"20% en acciones: nominal {p:+.4%}  real {real(p, cpi):+.4%}")
