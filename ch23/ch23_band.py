# 지출 상하한 한도 10% 를 한 줄기 가상 수익으로 따라간다 (표준 라이브러리)
RETURNS = [0.08, -0.22, -0.05, 0.12, 0.18, 0.15, 0.20, -0.02, 0.03, 0.05]
START, STEP, R = 0.0607, 0.10, 0.0278       # 시작률, 조정 폭, 할인 이율(가상)


def factor(years_left):
    """남은 햇수만큼 1씩 받는 확정 연금의 현가 (가상: 사망을 뺀 단순식)"""
    return sum((1 + R) ** -k for k in range(years_left))


HORIZON = 30
bal, pay, floor = 1.0, START, 0.0
base_ratio = 1.0 / (START * factor(HORIZON))
print("해   잔고   비율  지급   바닥  사건")
for t, ret in enumerate(RETURNS):
    note = ""
    if t:
        ratio = bal / (pay * factor(HORIZON - t)) / base_ratio
        new = pay
        if ratio < 0.8:
            new, note = pay * (1 - STEP), "줄임"
        elif ratio > 1.2:
            new, note = pay * (1 + STEP), "늘림"
        if new < floor:
            new, note = floor, "바닥"
        pay = new
    else:
        ratio = 1.0
    floor = max(floor, (1 - STEP) * pay)
    paid = min(pay, max(bal, 0.0))
    print(f"{t + 1:2d}  {bal:.3f}  {ratio:.2f}  {paid:.4f}  {floor:.4f}  {note}")
    bal = (bal - paid) * (1 + ret)
