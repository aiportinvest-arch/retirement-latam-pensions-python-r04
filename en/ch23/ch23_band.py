# Follow a 10% spending band along one made-up return path
RETURNS = [0.08, -0.22, -0.05, 0.12, 0.18, 0.15, 0.20, -0.02, 0.03, 0.05]
START, STEP, R = 0.0607, 0.10, 0.0278       # start rate, step, rate (made up)


def factor(years_left):
    """Present value of 1 a year for the years left (no mortality)."""
    return sum((1 + R) ** -k for k in range(years_left))


HORIZON = 30
bal, pay, floor = 1.0, START, 0.0
base_ratio = 1.0 / (START * factor(HORIZON))
print("yr  bal    ratio  pay    floor  event")
for t, ret in enumerate(RETURNS):
    note = ""
    if t:
        ratio = bal / (pay * factor(HORIZON - t)) / base_ratio
        new = pay
        if ratio < 0.8:
            new, note = pay * (1 - STEP), "cut"
        elif ratio > 1.2:
            new, note = pay * (1 + STEP), "raise"
        if new < floor:
            new, note = floor, "floor"
        pay = new
    else:
        ratio = 1.0
    floor = max(floor, (1 - STEP) * pay)
    paid = min(pay, max(bal, 0.0))
    print(f"{t + 1:2d}  {bal:.3f}  {ratio:.2f}  {paid:.4f}  {floor:.4f}  {note}")
    bal = (bal - paid) * (1 + ret)
