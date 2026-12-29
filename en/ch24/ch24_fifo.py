# First-in first-out by contribution, two tax methods (made-up data)
CONTRIB, R, YEARS = 100.0, 0.05, 4        # 100 a year, 5%, 4 years
TABLE = [(2, 0.35), (4, 0.30), (6, 0.25), (99, 0.20)]   # (max years held, rate)
FLAT_MONTHLY = 0.275                       # made-up marginal rate


def rate(held):
    return next(r for limit, r in TABLE if held <= limit)


lots = []                                  # [years held, basis, value]
for k in range(YEARS):
    age = YEARS - k
    lots.append([age, CONTRIB, CONTRIB * (1 + R) ** age])
total = sum(x[2] for x in lots)
need = total / 2                           # take half, all at once
reg_tax = gain = 0.0
print("lot held  taken   gain   rate  tax")
for i, (age, basis, value) in enumerate(lots, 1):
    take = min(need, value)
    if take <= 0:
        continue
    part = take * (1 - basis / value)      # gain part of the amount
    reg_tax += part * rate(age)
    gain += part
    need -= take
    print(f"{i:2d}  {age:3d}y {take:7.2f} {part:6.2f}  {rate(age):.0%} "
          f"{part * rate(age):5.2f}")
out = total / 2
print(f"withdrawn {out:.2f}, gain {gain:.2f} (basis is not taxed)")
print(f"regressive: after-tax share {1 - reg_tax / out:.3f}")
print(f"progressive (marginal {FLAT_MONTHLY:.1%}): after-tax share "
      f"{1 - gain * FLAT_MONTHLY / out:.3f}")
