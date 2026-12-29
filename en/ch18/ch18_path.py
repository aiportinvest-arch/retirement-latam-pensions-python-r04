"""Accumulate the default path and 60/40 by hand (made-up returns)."""
R_EQ, R_BOND, R_CASH = 0.06, 0.02, 0.00      # made-up real returns


def default_equity(age, scale=1.0):
    if age >= 65:
        return None                          # money-market fund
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
print("Balance at 65 (multiples of the yearly contribution)")
print(f"  fixed 60/40      {six:7.1f}")
print(f"  default path     {full:7.1f}  ({full / six - 1:+.1%})")
print(f"  75% of limits    {short:7.1f}  ({short / six - 1:+.1%})")
print("\nage  default equity  60/40")
for age in (25, 45, 59, 60, 64, 65):
    e = default_equity(age)
    text = "cash" if e is None else f"{e:.0%}"
    print(f"{age:>3}  {text:>14}  {0.6:>5.0%}")
