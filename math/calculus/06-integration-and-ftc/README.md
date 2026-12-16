# riemann sums, definite integrals, ftc, and u-substitution

riemann sum limits, integral properties, fundamental theorem of calculus (parts 1 & 2), signed vs total area, and integration by substitution.

[verification script](./src/integration_and_ftc.py) | [plot script](./src/plot_integration.py)

---

## riemann sums and signed vs total area

split $[a, b]$ into $n$ subintervals of width $\Delta x = (b - a)/n$ with right endpoints $c_k = a + k\Delta x$:

$$
\int_a^b f(x)\,dx = \lim_{n \to \infty} \sum_{k=1}^n f(c_k)\,\Delta x
$$

![riemann sums and signed vs total area](./assets/riemann_and_signed_area.png)

### computing $\int_0^2 (2x + 1)\,dx$ three ways

1. **riemann limit:** $\Delta x = 2/n$, $c_k = 2k/n$:

$$
\sum_{k=1}^n \left(\frac{4k}{n} + 1\right)\frac{2}{n}
= \frac{8}{n^2}\cdot\frac{n(n+1)}{2} + 2
= 6 + \frac{4}{n}
\xrightarrow{n \to \infty} 6
$$

2. **trapezoid area:** $\frac{1 + 5}{2} \cdot 2 = 6$.
3. **ftc part 2:** $\left[x^2 + x\right]_0^2 = 6$.

### signed integral vs geometric area

for $y = -x^2 - 2x = -x(x + 2)$ on $[-3, 2]$, the curve crosses the $x$-axis at $x = -2$ and $x = 0$. the signed integral is $-20/3$, while the total area splits at the roots:

$$
\text{total area}
= \left|\int_{-3}^{-2} y\,dx\right| + \left|\int_{-2}^{0} y\,dx\right| + \left|\int_{0}^{2} y\,dx\right|
= \frac{4}{3} + \frac{4}{3} + \frac{20}{3}
= \frac{28}{3}
$$

---

## max-min bound and fundamental theorem of calculus

![max-min integral bound and ftc part 1](./assets/ftc_and_maxmin_bound.png)

- **max-min inequality:** $\min f \cdot (b - a) \le \int_a^b f(x)\,dx \le \max f \cdot (b - a)$.
  since $0 \le \sqrt{1 + \cos x} \le \sqrt{2}$ on $[0, 1]$, we immediately get $\int_0^1 \sqrt{1 + \cos x}\,dx \le \sqrt{2}$.
- **ftc part 1 (with chain rule):**

$$
\frac{d}{dx}\int_a^{g(x)} f(t)\,dt = f(g(x)) \cdot g'(x)
$$

$$
\frac{d}{dx}\int_1^{x^2} \cos t\,dt = 2x\cos(x^2),
\qquad
\frac{d}{dx}\int_{1 + 3x^2}^{4} \frac{dt}{2 + e^t} = -\frac{6x}{2 + e^{1 + 3x^2}}
$$

---

## integration by u-substitution

set $u = g(x)$, $du = g'(x)\,dx$ so $\int f(g(x))g'(x)\,dx = \int f(u)\,du$.

| integral | substitution | result |
| :--- | :--- | :--- |
| $\int (x^3 + x)^5(3x^2 + 1)\,dx$ | $u = x^3 + x$ | $\dfrac{(x^3 + x)^6}{6} + C$ |
| $\int \sqrt{2x + 1}\,dx$ | $u = 2x + 1$ | $\dfrac{1}{3}(2x + 1)^{3/2} + C$ |
| $\int x\sqrt{2x + 1}\,dx$ | $u = 2x + 1,\; x = (u-1)/2$ | $\dfrac{1}{10}(2x+1)^{5/2} - \dfrac{1}{6}(2x+1)^{3/2} + C$ |
| $\int \dfrac{2z}{\sqrt[3]{z^2 + 1}}\,dz$ | $u = z^2 + 1$ | $\dfrac{3}{2}(z^2 + 1)^{2/3} + C$ |
| $\int x^2 e^{x^3}\,dx$ | $u = x^3$ | $\dfrac{1}{3}e^{x^3} + C$ |
| $\int \dfrac{dx}{e^x + e^{-x}}$ | multiply by $e^x/e^x$, $u = e^x$ | $\arctan(e^x) + C$ |
| $\int \sec x\,dx$ | multiply by $\dfrac{\sec x + \tan x}{\sec x + \tan x}$ | $\ln\|\sec x + \tan x\| + C$ |
