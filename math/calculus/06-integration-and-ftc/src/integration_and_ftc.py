import numpy as np
from scipy.integrate import quad
import sympy as sp


def riemann_sum_right(f, a, b, n):
    dx = (b - a) / n
    xs = a + dx * np.arange(1, n + 1)
    return float(np.sum(f(xs)) * dx)


def main():
    x, t, z = sp.symbols("x t z", real=True)

    # 1. riemann sum convergence for int_0^2 (2x + 1) dx = 6
    print("--- 1. riemann sum convergence for int_0^2 (2x + 1) dx ---")
    for n in [10, 100, 1000, 10000]:
        approx = riemann_sum_right(lambda v: 2.0 * v + 1.0, 0.0, 2.0, n)
        print(f"  n={n:<6d} -> {approx:.6f} (err={abs(approx - 6.0):.2e})")

    # 2. max-min bound check: int_0^1 sqrt(1 + cos x) dx <= sqrt(2)
    val_bound, _ = quad(lambda v: np.sqrt(1.0 + np.cos(v)), 0.0, 1.0)
    print(f"\n--- 2. max-min integral bound ---")
    print(f"  int_0^1 sqrt(1+cos x) dx = {val_bound:.6f} <= sqrt(2) = {np.sqrt(2.0):.6f} -> ok={val_bound <= np.sqrt(2.0)}")

    # 3. ftc part 1 with chain rule
    print("\n--- 3. ftc part 1 verification ---")
    ftc1_a = sp.diff(sp.integrate(sp.cos(t), (t, 1, x**2)), x)
    ftc1_b = sp.diff(sp.integrate(1 / (2 + sp.exp(t)), (t, 1 + 3 * x**2, 4)), x)
    print("  d/dx int_1^(x^2) cos(t) dt        =", ftc1_a, "| ok =", sp.simplify(ftc1_a - 2 * x * sp.cos(x**2)) == 0)
    expected_b = -6 * x / (2 + sp.exp(1 + 3 * x**2))
    print("  d/dx int_(1+3x^2)^4 dt/(2+e^t)    =", sp.simplify(ftc1_b), "| ok =", sp.simplify(ftc1_b - expected_b) == 0)

    # 4. signed vs total area for y = -x^2 - 2x on [-3, 2]
    print("\n--- 4. signed vs total area ---")
    y = -x**2 - 2 * x
    signed_area = sp.integrate(y, (x, -3, 2))
    total_area = (
        abs(sp.integrate(y, (x, -3, -2)))
        + abs(sp.integrate(y, (x, -2, 0)))
        + abs(sp.integrate(y, (x, 0, 2)))
    )
    print(f"  y = -x^2 - 2x on [-3, 2]: signed = {signed_area}, total area = {total_area} (expected 28/3)")

    # 5. u-substitution verification via differentiation
    print("\n--- 5. u-substitution antiderivatives ---")
    sub_cases = [
        ("(x^3+x)^5*(3x^2+1)", (x**3 + x) ** 5 * (3 * x**2 + 1), (x**3 + x) ** 6 / 6, x),
        ("x*sqrt(2x+1)", x * sp.sqrt(2 * x + 1), (2 * x + 1) ** sp.Rational(5, 2) / 10 - (2 * x + 1) ** sp.Rational(3, 2) / 6, x),
        ("2z/(z^2+1)^(1/3)", 2 * z / (z**2 + 1) ** sp.Rational(1, 3), sp.Rational(3, 2) * (z**2 + 1) ** sp.Rational(2, 3), z),
        ("x^2 * e^(x^3)", x**2 * sp.exp(x**3), sp.exp(x**3) / 3, x),
        ("1/(e^x + e^-x)", 1 / (sp.exp(x) + sp.exp(-x)), sp.atan(sp.exp(x)), x),
        ("sec(x)", sp.sec(x), sp.log(sp.sec(x) + sp.tan(x)), x),
    ]
    for label, integrand, antideriv, var in sub_cases:
        diff_zero = sp.simplify(sp.diff(antideriv, var) - integrand) == 0
        print(f"  int {label:22s} -> d/d{var} matches integrand: {diff_zero}")


if __name__ == "__main__":
    main()
