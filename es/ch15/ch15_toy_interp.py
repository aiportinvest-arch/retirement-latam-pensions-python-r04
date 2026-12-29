"""Datos ficticios: interpola límites por edad y quita meses vacíos."""

LIMIT = [(26, .60), (29, .5948), (34, .5762), (39, .5517), (44, .5215),
         (49, .4773), (54, .4112), (59, .30), (64, .1577), (65, .15)]


def equity(age, scale=1.0):
    a0, v0 = LIMIT[0]
    if age <= a0:
        return v0 * scale
    for a1, v1 in LIMIT[1:]:
        if age <= a1:
            return (v0 + (v1 - v0) * (age - a0) / (a1 - a0)) * scale
        a0, v0 = a1, v1
    return v0 * scale


print("edad  límite%  x0.75%")
for age in (25, 30, 40, 50, 55, 60, 63, 65, 70):
    print(f"{age:4d}{equity(age) * 100:9.2f}{equity(age, .75) * 100:8.2f}")
for scale in (1.0, 0.75):
    early = sum(equity(a, scale) for a in range(25, 45)) / 20
    late = sum(equity(a, scale) for a in range(45, 65)) / 20
    print(f"escala {scale}: 25-44 años {early:.1%}, "
          f"45-64 años {late:.1%}")

# borra la fila de los meses arrastrados antes de remuestrear
# (doce meses ficticios)
months = [f"2020-{m:02d}" for m in range(1, 13)]
y10 = [6.1, None, None, 6.3, 6.4, None, 6.2, 6.2, 6.0, None, 5.9, 5.8]
filled, carried, last = [], [], None
for m, v in zip(months, y10):
    if v is None:
        carried.append(m)
    else:
        last = v
    filled.append(last)
keep = [m for m in months if m not in carried]
print("meses arrastrados", carried)
print("meses que quedan %d / %d" % (len(keep), len(months)))
