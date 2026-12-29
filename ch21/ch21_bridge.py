"""두 연금의 세 경로를 가상 수익률로 다시 쓴다."""
G_USD, FX_DROP, G_MX = 1.01, 0.02, 1.03     # 모두 가상
AGES = range(62, 96)


def path_a(bal):
    value = bal * (G_MX / (1 + FX_DROP)) ** 3
    pay0, w, out = 0.04 * value, value, []
    for age in AGES:
        extra = 0.0
        if age >= 65:
            extra = min(pay0, max(w, 0.0))
            w = (w - extra) * G_USD
        out.append(0.70 + extra)
    return out


def path_b(bal):
    w, pay0, out = bal, 0.0, []
    for age in AGES:
        if age < 70:
            pay = min(0.70, max(w, 0.0))
            out.append(pay)
        else:
            if age == 70:
                pay0 = 0.04 * max(w, 0.0)
            pay = min(pay0, max(w, 0.0))
            out.append(1.24 + pay)
        w = (w - pay) * G_USD
    return out


for bal in (2.0, 5.0):
    print(f"Afore 잔고 {bal:.0f}")
    for name, inc in (("A", path_a(bal)), ("B", path_b(bal))):
        low = [age for age, v in zip(AGES, inc) if v < 0.5]
        span = f"{low[0]}~{low[-1]}" if low else "없음"
        total = sum(inc) / len(inc)
        print(f"  {name}: 62세 {inc[0]:.2f} 68세 {inc[6]:.2f} "
              f"75세 {inc[13]:.2f} 평균 {total:.2f} 0.5미만 {span}")
