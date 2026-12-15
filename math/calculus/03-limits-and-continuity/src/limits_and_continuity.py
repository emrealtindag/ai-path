import numpy as np
import sympy as sp


def bisection_root(f, a, b, tol=1e-10, max_iter=100):
    fa, fb = f(a), f(b)
    if fa * fb > 0:
        raise ValueError("f(a) and f(b) must have opposite signs for IVT bisection")
    for _ in range(max_iter):
        mid = 0.5 * (a + b)
        fmid = f(mid)
        if abs(fmid) < tol or 0.5 * (b - a) < tol:
            return mid
        if fa * fmid < 0:
            b, fb = mid, fmid
        else:
            a, fa = mid, fmid
    return 0.5 * (a + b)


def verify_limits():
    x, h, t = sp.symbols("x h t", real=True)
    cases = [
        ("lim_{h->0} (sqrt(5h+4)-2)/h", (sp.sqrt(5 * h + 4) - 2) / h, h, 0, sp.Rational(5, 4)),
        ("lim_{x->-3} (x+3)/(x^2+4x+3)", (x + 3) / (x**2 + 4 * x + 3), x, -3, sp.Rational(-1, 2)),
        ("lim_{x->0} (1/(x-1)+1/(x+1))/x", (1 / (x - 1) + 1 / (x + 1)) / x, x, 0, sp.Integer(-2)),
        ("lim_{x->2} (x^3-8)/(x^4-16)", (x**3 - 8) / (x**4 - 16), x, 2, sp.Rational(3, 8)),
        ("lim_{x->1} (sqrt(x)-x^2)/(1-sqrt(x))", (sp.sqrt(x) - x**2) / (1 - sp.sqrt(x)), x, 1, sp.Integer(3)),
        ("lim_{x->0} (x - x*cos(x))/sin(3x)^2", (x - x * sp.cos(x)) / sp.sin(3 * x) ** 2, x, 0, sp.Integer(0)),
        ("lim_{t->0} sin(1-cos(t))/(1-cos(t))", sp.sin(1 - sp.cos(t)) / (1 - sp.cos(t)), t, 0, sp.Integer(1)),
    ]
    results = []
    for label, expr, var, pt, expected in cases:
        val = sp.limit(expr, var, pt)
        results.append((label, val, expected, val == expected))
    return results


def main():
    print("--- 1. symbolic limit verification ---")
    for label, val, expected, ok in verify_limits():
        print(f"  {label:40s} = {str(val):6s} (expected {expected}) -> ok={ok}")

    print("\n--- 2. ivt root existence via bisection ---")
    r1 = bisection_root(lambda v: v**3 - v - 1.0, 1.0, 2.0)
    print(f"  x^3 - x - 1 = 0 in [1, 2]           -> c = {r1:.8f}, f(c) = {r1**3 - r1 - 1.0:.2e}")

    f2 = lambda v: np.sqrt(2.0 * v + 5.0) - 4.0 + v**2
    r2 = bisection_root(f2, 0.0, 2.0)
    print(f"  sqrt(2x+5) = 4 - x^2 in [0, 2]      -> c = {r2:.8f}, f(c) = {f2(r2):.2e}")

    print("\n--- 3. asymptotes verification ---")
    x = sp.Symbol("x", real=True)
    y1 = (x + 3) / (x + 2)
    print("  y = (x+3)/(x+2):")
    print("    x -> -2+ :", sp.limit(y1, x, -2, dir="+"))
    print("    x -> -2- :", sp.limit(y1, x, -2, dir="-"))
    print("    x -> +oo :", sp.limit(y1, x, sp.oo))

    y2 = -8 / (x**2 - 4)
    print("  f(x) = -8/(x^2-4):")
    print("    x ->  2+ :", sp.limit(y2, x, 2, dir="+"))
    print("    x ->  2- :", sp.limit(y2, x, 2, dir="-"))
    print("    x -> +oo :", sp.limit(y2, x, sp.oo))


if __name__ == "__main__":
    main()
