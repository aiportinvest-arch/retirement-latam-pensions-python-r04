"""가상 수익률: 운용사 차이를 40년 잔고 차이로 바꾸는 식을 다시 쓴다."""
N = 40


def fv(r):
    return (1 + r) * ((1 + r) ** N - 1) / r if abs(r) > 1e-12 else float(N)


def pct(v, q):                       # numpy 의 기본(선형) 백분위
    k = (len(v) - 1) * q / 100
    lo = int(k)
    hi = min(lo + 1, len(v) - 1)
    return v[lo] + (v[hi] - v[lo]) * (k - lo)


def spread(vals_pct):
    v = sorted(x / 100 for x in vals_pct)
    r = pct(v, 50)
    out = {}
    for name, dr in (("max-min", v[-1] - v[0]),
                     ("p75-p25", pct(v, 75) - pct(v, 25))):
        out[name] = (dr, fv(r + dr / 2) / fv(r - dr / 2) - 1)
    return r, out


SAMPLES = {"tight (가상 5곳)": [4.0, 4.1, 4.2, 4.3, 4.4],
           "one outlier (가상)": [4.0, 4.1, 4.2, 4.3, 5.9],
           "wide (가상 10곳)": [2.2 + 0.25 * i for i in range(10)]}
for name, vals in SAMPLES.items():
    r, out = spread(vals)
    print(f"{name}: median {r:.2%}")
    for k, (dr, ch) in out.items():
        print(f"   {k}: dr {dr * 100:.2f}%p -> balance {ch:+.1%}")
dr = 0.01
print("같은 1%p 차이가 가운데값에 따라 주는 잔고 차이")
for r in (0.0, 0.02, 0.04, 0.06):
    print(f"   r {r:.0%}: {fv(r + dr / 2) / fv(r - dr / 2) - 1:+.1%}")
