"""Reescribe con la biblioteca estándar la fórmula que va de la tabla
de mortalidad a la probabilidad de supervivencia.

La entrada es una mortalidad inventada de forma Gompertz. No es la tabla
de ningún país.
"""
import math

MAX_AGE = 110


def toy_qx(a: float = 0.0100, b: float = 0.095) -> list:
    """Tabla inventada: mortalidad a a los 65, que crece a ritmo b."""
    q = [min(1.0, a * math.exp(b * (x - 65))) for x in range(MAX_AGE + 1)]
    q[MAX_AGE] = 1.0
    return q


def survival(q: list, age0: int) -> list:
    """S[t] = probabilidad de que quien vive a la edad age0 siga vivo
    al inicio del año t."""
    out = [1.0]
    for x in range(age0, MAX_AGE + 1):
        out.append(out[-1] * (1 - q[x]))
    return out


def scaled(q: list, s: float) -> list:
    out = [min(v * s, 1.0) for v in q]
    out[MAX_AGE] = 1.0
    return out


def life_years(S: list) -> float:
    """Años esperados por vivir (supervivencias, sin el año en curso)."""
    return sum(S[1:])


def annuity(S: list, r: float) -> float:
    return sum(p * (1 + r) ** -k for k, p in enumerate(S))


if __name__ == "__main__":
    base = toy_qx()
    print("mortalidad inventada: 65 años", base[65],
          " 85 años", round(base[85], 4))
    print(f"{'s':>5} {'esperanza':>9} {'S(85)':>7} {'S(95)':>7}"
          f" {'factor':>7}")
    for s in (1.00, 0.85, 0.70):
        S = survival(scaled(base, s), 65)
        print(f"{s:5.2f} {life_years(S):9.2f} {S[20]:7.3f} {S[30]:7.3f}"
              f" {annuity(S, 0.03):7.3f}")
    S = survival(base, 65)
    print("largo de S", len(S), " último valor", S[-1])
    print("con el producto: S(2) =",
          round((1 - base[65]) * (1 - base[66]), 8), "=", round(S[2], 8))
