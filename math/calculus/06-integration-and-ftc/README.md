# riemann sums, definite integrals, fundamental theorem of calculus, and u-substitution

derivations and numerical verifications for antiderivatives, riemann sum limits, definite integral rules, the fundamental theorem of calculus (parts 1 & 2), signed vs total area, and integration by substitution

[runnable script: src/integration_and_ftc.py](./src/integration_and_ftc.py) | [plot script: src/plot_integration.py](./src/plot_integration.py)

![riemann sums and signed vs total area](./assets/riemann_and_signed_area.png)

---

## riemann sums and the definite integral

partition $[a, b]$ into $n$ equal subintervals of width $\Delta x = \frac{b - a}{n}$ with right-endpoint sample points $c_k = a + k\Delta x$:

$$
\int_a^b f(x)\,dx = \lim_{n \to \infty} \sum_{k=1}^n f(c_k)\,\Delta x
$$

### worked example: $\int_0^2 (2x + 1)\,dx$ three ways

1. **riemann sum limit:** $\Delta x = \frac{2}{n}$, $c_k = \frac{2k}{n}$, $f(c_k) = \frac{4k}{n} + 1$:
   $$\sum_{k=1}^n \left(\frac{4k}{n} + 1\right)\frac{2}{n} = \frac{8}{n^2}\cdot\frac{n(n+1)}{2} + 2 = 4 + \frac{4}{n} + 2 \xrightarrow{n \to \infty} 6$$
2. **trapezoid geometry:** base $2$, parallel sides $f(0) = 1$ and $f(2) = 5 \implies A = \frac{1 + 5}{2}\cdot 2 = 6$.
3. **ftc part 2:** $\left[x^2 + x\right]_0^2 = (4 + 2) - 0 = 6$.

### definite integral rules and max-min bound

- reversal: $\int_b^a f(x)\,dx = -\int_a^b f(x)\,dx$
- additivity: $\int_a^b f + \int_b^c f = \int_a^c f$
- max-min inequality: $\min f \cdot (b - a) \le \int_a^b f(x)\,dx \le \max f \cdot (b - a)$
  - example: on $[0, 1]$, $-1 \le \cos x \le 1 \implies 0 \le \sqrt{1 + \cos x} \le \sqrt{2} \implies \int_0^1 \sqrt{1 + \cos x}\,dx \le \sqrt{2}$.

---

## fundamental theorem of calculus (ftc)

- **mean value theorem for definite integrals:** if $f$ is continuous on $[a, b]$, there exists $c \in [a, b]$ with $f(c) = \frac{1}{b - a}\int_a^b f(x)\,dx$.
- **ftc part 1 (differentiating an integral):**
  $$\frac{d}{dx}\int_a^{g(x)} f(t)\,dt = f(g(x)) \cdot g'(x)$$
  worked examples:
  - $\frac{d}{dx}\int_1^{x^2} \cos t\,dt = \cos(x^2)\cdot 2x$
  - $\frac{d}{dx}\int_{1+3x^2}^{4} \frac{1}{2 + e^t}\,dt = -\frac{6x}{2 + e^{1 + 3x^2}}$
- **ftc part 2 (evaluation theorem):** if $F' = f$ on $[a, b]$, then $\int_a^b f(x)\,dx = F(b) - F(a)$.

---

## signed integral vs total geometric area

regions below the $x$-axis contribute negative signed values to $\int_a^b f(x)\,dx$. to find **total area**, split at the roots of $f$ and sum absolute values:

- **$f(x) = x^2 - 4$ on $[-2, 2]$:** signed integral is $-\frac{32}{3}$, total area is $\left|-\frac{32}{3}\right| = \frac{32}{3}$.
- **$y = -x^2 - 2x = -x(x + 2)$ on $[-3, 2]$:** roots at $x = -2, 0$:
  $$\left|\int_{-3}^{-2} y\,dx\right| + \left|\int_{-2}^{0} y\,dx\right| + \left|\int_{0}^{2} y\,dx\right| = \left|-\frac{4}{3}\right| + \left|\frac{4}{3}\right| + \left|-\frac{20}{3}\right| = \frac{28}{3}$$

---

## integration by u-substitution

if $u = g(x)$ so $du = g'(x)\,dx$, then $\int f(g(x))g'(x)\,dx = \int f(u)\,du$.

**worked examples:**

1. $\int (x^3 + x)^5(3x^2 + 1)\,dx \xrightarrow{u = x^3 + x} \frac{(x^3 + x)^6}{6} + C$
2. $\int \sqrt{2x + 1}\,dx \xrightarrow{u = 2x + 1} \frac{1}{3}(2x + 1)^{3/2} + C$
3. $\int x\sqrt{2x + 1}\,dx \xrightarrow{u = 2x + 1,\; x = (u-1)/2} \frac{1}{4}\left(\frac{2}{5}(2x+1)^{5/2} - \frac{2}{3}(2x+1)^{3/2}\right) + C$
4. $\int \frac{2z}{\sqrt[3]{z^2 + 1}}\,dz \xrightarrow{u = z^2 + 1} \frac{3}{2}(z^2 + 1)^{2/3} + C$
5. $\int x^2 e^{x^3}\,dx \xrightarrow{u = x^3} \frac{1}{3}e^{x^3} + C$
6. $\int \frac{dx}{e^x + e^{-x}} = \int \frac{e^x\,dx}{(e^x)^2 + 1} \xrightarrow{u = e^x} \arctan(e^x) + C$
7. $\int \sec x\,dx = \int \frac{\sec^2 x + \sec x\tan x}{\sec x + \tan x}\,dx \xrightarrow{u = \sec x + \tan x} \ln|\sec x + \tan x| + C$
