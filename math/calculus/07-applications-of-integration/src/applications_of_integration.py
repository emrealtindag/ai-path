import numpy as np
from scipy.integrate import quad
import sympy as sp


def simpson_integrate(f, a, b, n=1000):
    if n % 2 != 0:
        n += 1
    xs = np.linspace(a, b, n + 1)
    ys = f(xs)
    h = (b - a) / n
    return float((h / 3.0) * (ys[0] + ys[-1] + 4.0 * np.sum(ys[1:-1:2]) + 2.0 * np.sum(ys[2:-2:2])))


def main():
    x, y = sp.symbols("x y", real=True)

    # 1. symmetric interval even function
    print("--- 1. even symmetry integral ---")
    even_full = sp.integrate(x**4 - 4 * x**2 + 6, (x, -2, 2))
    even_half = 2 * sp.integrate(x**4 - 4 * x**2 + 6, (x, 0, 2))
    print(f"  int_-2^2 (x^4 - 4x^2 + 6) dx = {even_full} | 2*int_0^2 = {even_half} | match={even_full == even_half}")

    # 2. areas between curves
    print("\n--- 2. areas between curves ---")
    a1_sym = sp.integrate(2 * sp.exp(-x) + x - sp.exp(x) / 2, (x, 0, 1))
    a1_num = simpson_integrate(lambda v: 2 * np.exp(-v) + v - 0.5 * np.exp(v), 0.0, 1.0)
    print(f"  ex4 (2e^-x+x vs e^x/2):   exact={float(a1_sym):.6f}, simpson={a1_num:.6f}")

    a2_sym = sp.integrate((2 - x**2) - (-x), (x, -1, 2))
    print(f"  ex5 (2-x^2 vs -x):        exact={a2_sym} (expected 9/2)")

    a3_sym = sp.integrate((12 * y**2 - 12 * y**3) - (2 * y**2 - 2 * y), (y, 0, 1))
    print(f"  horizontal dy area:       exact={a3_sym} (expected 4/3)")

    a4_dy = sp.integrate((2 - y) - sp.sqrt(y), (y, 0, 1))
    a4_dx = sp.integrate(x**2, (x, 0, 1)) + sp.integrate(2 - x, (x, 1, 2))
    print(f"  two ways (dx vs dy):      dy={a4_dy}, dx={a4_dx}, match={a4_dy == a4_dx}")

    # 3. disk method volumes of revolution
    print("\n--- 3. volumes of revolution (disk method) ---")
    v1 = sp.integrate(sp.pi * (sp.sqrt(x)) ** 2, (x, 0, 4))
    v2 = sp.integrate(sp.pi * (sp.sqrt(x) - 1) ** 2, (x, 1, 4))
    v3 = sp.integrate(sp.pi * (2 / y) ** 2, (y, 1, 4))
    v4 = sp.integrate(sp.pi * (2 - y**2) ** 2, (y, -sp.sqrt(2), sp.sqrt(2)))

    v2_quad, _ = quad(lambda t: np.pi * (np.sqrt(t) - 1.0) ** 2, 1.0, 4.0)
    v4_quad, _ = quad(lambda t: np.pi * (2.0 - t**2) ** 2, -np.sqrt(2.0), np.sqrt(2.0))

    print(f"  y=sqrt(x) about x-axis:       V = {v1} (expected 8*pi)")
    print(f"  y=sqrt(x) about y=1:          V = {v2} ({float(v2):.6f} vs quad {v2_quad:.6f})")
    print(f"  x=2/y about y-axis [1,4]:     V = {v3} (expected 3*pi)")
    print(f"  x=y^2+1 about x=3:            V = {sp.simplify(v4)} ({float(v4):.6f} vs quad {v4_quad:.6f})")


if __name__ == "__main__":
    main()
