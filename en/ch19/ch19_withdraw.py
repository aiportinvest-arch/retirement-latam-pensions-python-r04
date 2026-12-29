"""Cost of an early withdrawal by hand (made-up returns, 40 years)."""


def growth(age):
    """Made-up real return at that age (default-path shape)."""
    return 0.045 if age < 60 else 0.02


def balance(takes):
    b = 0.0
    for age in range(25, 65):
        b *= 1 - takes.get(age, 0.0)       # withdraw before contributing
        b = (b + 1.0) * (1 + growth(age))
    return b


def before(age):
    """Balance at age (just before the withdrawal)."""
    b = 0.0
    for a in range(25, age):
        b = (b + 1.0) * (1 + growth(a))
    return b


def future_share(age):
    """Share of the age-65 balance grown from the balance at age."""
    grow = 1.0
    for a in range(age, 65):
        grow *= 1 + growth(a)
    return before(age) * grow / balance({})


print("age  share of bal.  10%  25%  50%")
for age in (30, 40, 50):
    share = future_share(age)
    row = [balance({age: f}) / balance({}) - 1 for f in (0.1, 0.25, 0.5)]
    print(f"{age:>3}  {share:13.1%}  " +
          "  ".join(f"{x:+.1%}" for x in row))
split = {50: 0.5 / 3, 51: 0.5 / 3, 52: 0.5 / 3}
print("50% at 50 split in three:",
      f"{balance(split) / balance({}) - 1:+.1%}")
