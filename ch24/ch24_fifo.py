# 납입 회차별 선입선출과 두 세금 방식 (표준 라이브러리, 가상 입력)
CONTRIB, R, YEARS = 100.0, 0.05, 4        # 해마다 100, 수익 5%, 4년 납입
TABLE = [(2, 0.35), (4, 0.30), (6, 0.25), (99, 0.20)]   # (보유 햇수 상한, 세율)
FLAT_MONTHLY = 0.275                       # 누진 방식의 가상 한계세율


def rate(held):
    return next(r for limit, r in TABLE if held <= limit)


lots = []                                  # [보유 햇수, 원금, 평가액]
for k in range(YEARS):
    age = YEARS - k
    lots.append([age, CONTRIB, CONTRIB * (1 + R) ** age])
total = sum(x[2] for x in lots)
need = total / 2                           # 절반만 한 번에 인출
reg_tax = gain = 0.0
print("회차 보유 인출액   이익   세율  세금")
for i, (age, basis, value) in enumerate(lots, 1):
    take = min(need, value)
    if take <= 0:
        continue
    part = take * (1 - basis / value)      # 인출액 가운데 이익 몫
    reg_tax += part * rate(age)
    gain += part
    need -= take
    print(f"{i:2d}  {age:3d}년 {take:7.2f} {part:6.2f}  {rate(age):.0%} "
          f"{part * rate(age):5.2f}")
out = total / 2
print(f"인출 {out:.2f}, 그중 이익 {gain:.2f} (원금은 과세하지 않는다)")
print(f"체감 방식: 세후 {1 - reg_tax / out:.3f}")
print(f"누진 방식(한계세율 {FLAT_MONTHLY:.1%}): 세후 "
      f"{1 - gain * FLAT_MONTHLY / out:.3f}")
