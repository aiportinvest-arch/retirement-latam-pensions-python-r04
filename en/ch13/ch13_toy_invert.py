"""Made-up curves: rewrite the guarded inversion that finds the root
nearest the starting point."""


def invert(grid, f, base=1.0, flat=1e-6):
    i0 = min(range(len(grid)), key=lambda i: abs(grid[i] - base))
    if f[i0] == 0:
        return grid[i0], None
    found = []
    for step in (-1, 1):
        j = i0
        while 0 <= j + step < len(grid):
            a, b = f[j], f[j + step]
            if b == 0 or (a > 0) != (b > 0):
                x0, x1 = grid[j], grid[j + step]
                root = x1 if b == 0 else x0 + (x1 - x0) * a / (a - b)
                found.append((abs(root - base), root))
                break
            j += step
    if found:
        return min(found)[1], None
    lo, hi = max(i0 - 1, 0), min(i0 + 1, len(grid) - 1)
    slope = (f[hi] - f[lo]) / (grid[hi] - grid[lo])
    reason = "flat" if abs(slope) < flat else "moves away (no crossing)"
    return None, reason


grid = [round(0.40 + 0.005 * i, 3) for i in range(161)]     # 0.40~1.20
CURVES = {
    "single root 0.795": [x - 0.795 for x in grid],
    "two roots": [(x - 0.45) * (x - 1.15) for x in grid],
    "flat 0.02": [0.02 for _ in grid],
    "positive, rising": [0.02 + (x - 0.30) for x in grid],
}
for name, f in CURVES.items():
    root, why = invert(grid, f)
    shown = root if root is None else round(root, 4)
    print(f"{name:18s} root={shown} {why or ''}")
