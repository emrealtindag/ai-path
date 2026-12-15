import numpy as np
import sympy as sp


def closed_interval_extrema(expr, var, a, b):
    deriv = sp.diff(expr, var)
    crit = [c for c in sp.solve(deriv, var) if c.is_real and a <= c <= b]
    candidates = [sp.sympify(a), sp.sympify(b)] + crit
    evaluated = [(pt, float(expr.subs(var, pt))) for pt in candidates]
    min_pt = min(evaluated, key=lambda pair: pair[1])
    max_pt = max(evaluated, key=lambda pair: pair[1])
    return min_pt, max_pt


def main():
    x = sp.Symbol("x", real=True)

    # 1. closed-interval absolute extrema
    print("--- 1. closed-interval extrema ---")
    min1, max1 = closed_interval_extrema(x**2, x, -2, 1)
    print(f"  f(x)=x^2 on [-2, 1]            -> min={min1}, max={max1}")
    min2, max2 = closed_interval_extrema(10 * x * (2 - sp.log(x)), x, 1, sp.E**2)
    print(f"  f(x)=10x(2-ln x) on [1, e^2]   -> min=({min2[0]}, {min2[1]:.4f}), max=({max2[0]}, {max2[1]:.4f})")

    # 2. first & second derivative tests on f(x) = (x^2 - 3) * e^x
    print("\n--- 2. critical points of (x^2 - 3)e^x ---")
    f_exp = (x**2 - 3) * sp.exp(x)
    df_exp = sp.diff(f_exp, x)
    d2f_exp = sp.diff(df_exp, x)
    for c in sp.solve(df_exp, x):
        concavity = float(d2f_exp.subs(x, c))
        kind = "local min" if concavity > 0 else "local max"
        print(f"  x = {c}: f''(x) = {concavity:.4f} -> {kind}")

    # 3. curve sketching verification
    print("\n--- 3. curve sketching examples ---")
    f_ex8 = (x + 1) ** 2 / (1 + x**2)
    crit_8 = sp.solve(sp.diff(f_ex8, x), x)
    infl_8 = sp.solve(sp.diff(f_ex8, x, 2), x)
    ha_8 = sp.limit(f_ex8, x, sp.oo)
    print(f"  (x+1)^2/(1+x^2): crit={crit_8}, inflection={infl_8}, HA y={ha_8}")

    f_ex9 = (x**2 + 4) / (2 * x)
    crit_9 = sp.solve(sp.diff(f_ex9, x), x)
    oblique_diff = sp.limit(f_ex9 - x / 2, x, sp.oo)
    print(f"  (x^2+4)/(2x):    crit={crit_9}, lim(f(x) - x/2)={oblique_diff}")

    f_ex10 = sp.exp(2 / x)
    infl_10 = sp.solve(sp.diff(f_ex10, x, 2), x)
    print(f"  e^(2/x):         inflection={infl_10}, lim(x->0+)={sp.limit(f_ex10, x, 0, '+')}, lim(x->0-)={sp.limit(f_ex10, x, 0, '-')}")

    # 4. L'Hopital's rule limits
    print("\n--- 4. l'hopital's rule verification ---")
    lh_cases = [
        ("(3x - sin x)/x at 0", (3 * x - sp.sin(x)) / x, 0, "+", sp.Integer(2)),
        ("(sqrt(1+x)-1)/x at 0", (sp.sqrt(1 + x) - 1) / x, 0, "+", sp.Rational(1, 2)),
        ("(sqrt(1+x)-1-x/2)/x^2 at 0", (sp.sqrt(1 + x) - 1 - x / 2) / x**2, 0, "+", sp.Rational(-1, 8)),
        ("(x - sin x)/x^3 at 0", (x - sp.sin(x)) / x**3, 0, "+", sp.Rational(1, 6)),
        ("x * sin(1/x) at oo", x * sp.sin(1 / x), sp.oo, "+", sp.Integer(1)),
        ("sqrt(x) * ln(x) at 0+", sp.sqrt(x) * sp.log(x), 0, "+", sp.Integer(0)),
        ("1/sin(x) - 1/x at 0", 1 / sp.sin(x) - 1 / x, 0, "+", sp.Integer(0)),
    ]
    for label, expr, pt, direction, expected in lh_cases:
        val = sp.limit(expr, x, pt, dir=direction)
        print(f"  {label:32s} = {str(val):6s} (expected {expected}) -> ok={val == expected}")


if __name__ == "__main__":
    main()
