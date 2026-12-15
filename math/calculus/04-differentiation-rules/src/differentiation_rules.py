import numpy as np
import sympy as sp


def central_diff(f, x, h=1e-6):
    return (f(x + h) - f(x - h)) / (2.0 * h)


def main():
    x, t = sp.symbols("x t", positive=True)

    # 1. repeated chain rule
    y1 = sp.exp(sp.cos(x))
    dy1 = sp.diff(y1, x)
    g = sp.tan(5 - sp.sin(2 * t))
    dg = sp.diff(g, t)
    print("--- 1. repeated chain rule ---")
    print("  d/dx [e^(cos x)]        =", dy1)
    print("  d/dt [tan(5 - sin 2t)]  =", sp.simplify(dg))

    # 2. implicit differentiation: x^2 + y^2 = 25 at (3, -4)
    xi, yi = sp.symbols("xi yi", real=True)
    circle_eq = xi**2 + yi**2 - 25
    dy_dx_implicit = -sp.diff(circle_eq, xi) / sp.diff(circle_eq, yi)
    slope_at_pt = dy_dx_implicit.subs({xi: 3, yi: -4})
    print("\n--- 2. implicit differentiation ---")
    print("  dy/dx for x^2 + y^2 = 25:", dy_dx_implicit, "| at (3, -4):", slope_at_pt)

    # 3. inverse function derivative reciprocity: f(x) = x^3 + x, a = 2, b = 10
    f_inv_demo = x**3 + x
    a_val = 2.0
    b_val = float(f_inv_demo.subs(x, a_val))
    f_prime_a = float(sp.diff(f_inv_demo, x).subs(x, a_val))
    # numerical inverse via Newton's method around a_val
    def f_inv_num(y_target):
        guess = a_val
        for _ in range(15):
            guess -= (guess**3 + guess - y_target) / (3 * guess**2 + 1)
        return guess
    inv_slope_num = central_diff(f_inv_num, b_val)
    print("\n--- 3. inverse derivative reciprocity ---")
    print(f"  1/f'({a_val}) = {1.0 / f_prime_a:.8f} | numerical (f^-1)'({b_val}) = {inv_slope_num:.8f}")

    # 4. logarithmic differentiation: y = (x^2+1)*sqrt(x+3)/(x-1) and y = x^x
    y_rat = (x**2 + 1) * sp.sqrt(x + 3) / (x - 1)
    dy_rat_expected = y_rat * (2 * x / (x**2 + 1) + sp.Rational(1, 2) / (x + 3) - 1 / (x - 1))
    rat_match = sp.simplify(sp.diff(y_rat, x) - dy_rat_expected) == 0

    y_xx = x**x
    dy_xx_expected = x**x * (sp.log(x) + 1)
    xx_match = sp.simplify(sp.diff(y_xx, x) - dy_xx_expected) == 0
    num_xx_at_2 = central_diff(lambda v: v**v, 2.0)
    exact_xx_at_2 = float(dy_xx_expected.subs(x, 2.0))

    print("\n--- 4. logarithmic differentiation ---")
    print("  rational/radical formula exact match:", rat_match)
    print("  d/dx (x^x) == x^x (ln x + 1) match:  ", xx_match)
    print(f"  at x=2: exact={exact_xx_at_2:.8f}, finite_diff={num_xx_at_2:.8f}")


if __name__ == "__main__":
    main()
