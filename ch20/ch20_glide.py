"""콜롬비아 기본 경로 두 해석을 표준 라이브러리로 다시 쓴다."""
FUND = {"보수": 0.20, "중립": 0.45, "고위험": 0.70}


def glide(age, start, frm, to):
    k = min(max(age - start + 1, 0), 5)          # 해마다 20%p, 다섯 번
    return frm + (to - frm) * k / 5


def path(age, kind="a", scale=1.0):
    c, m, h = (FUND[k] * scale for k in ("보수", "중립", "고위험"))
    if kind == "b" and age < 57:
        return h if age < 47 else glide(age, 47, h, m)
    return m if age < 57 else glide(age, 57, m, c)


print("나이   (a)    (b)   60/40")
for age in (30, 46, 47, 49, 51, 56, 57, 59, 61, 65):
    print(f"{age:>3}  {path(age):5.0%}  {path(age, 'b'):5.0%}   60%")
for kind in "ab":
    years = range(25, 65)
    avg = sum(path(a, kind) for a in years) / 40
    print(f"해석 ({kind}) 25~64세 평균 주식 비중: {avg:.1%}")


def balance(weight, r_eq=0.06, r_bond=0.025):
    """나이별 주식 비중으로 40년 적립(수익률은 가상)."""
    b = 0.0
    for age in range(25, 65):
        e = weight(age)
        b = (b + 1.0) * (1 + e * r_eq + (1 - e) * r_bond)
    return b


six = balance(lambda a: 0.60)
print("\n65세 잔고(연 적립액의 배수, 가상 수익률)")
print(f"  60/40   {six:6.1f}")
for kind in "ab":
    v = balance(lambda a: path(a, kind))
    print(f"  해석 {kind}  {v:6.1f}  ({v / six - 1:+.1%})")
