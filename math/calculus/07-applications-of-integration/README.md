# applications of integration: symmetry, areas between curves, and volumes of revolution

derivations and numerical verifications for trigonometric-identity integrals, even/odd symmetry on symmetric intervals, areas between curves (in $x$ and $y$), and volumes of revolution via cross-sections and the disk method

[runnable script: src/applications_of_integration.py](./src/applications_of_integration.py) | [plot script: src/plot_applications_int.py](./src/plot_applications_int.py)

![area between curves and disk method 3d solid](./assets/areas_and_disk_volumes.png)

---

## half-angle trig integrals and symmetric intervals

using $\sin^2 x = \frac{1 - \cos(2x)}{2}$ and $\cos^2 x = \frac{1 + \cos(2x)}{2}$:

$$
\int \sin^2 x\,dx = \frac{x}{2} - \frac{\sin(2x)}{4} + C, \qquad \int \cos^2 x\,dx = \frac{x}{2} + \frac{\sin(2x)}{4} + C
$$

**symmetry theorem on $[-a, a]$:**
- if $f$ is **even** ($f(-x) = f(x)$): $\int_{-a}^{a} f(x)\,dx = 2\int_0^a f(x)\,dx$.
- if $f$ is **odd** ($f(-x) = -f(x)$): $\int_{-a}^{a} f(x)\,dx = 0$.

example: $\int_{-2}^{2} (x^4 - 4x^2 + 6)\,dx = 2\int_0^2 (x^4 - 4x^2 + 6)\,dx = \frac{232}{15}$.

---

## area between curves

if $f(x) \ge g(x)$ on $[a, b]$:

$$
A = \int_a^b \left[f(x) - g(x)\right]\,dx
$$

when curves are expressed cleanly as functions of $y$, integrate horizontally: $A = \int_c^d [x_{\text{right}}(y) - x_{\text{left}}(y)]\,dy$.

**worked examples:**

1. **$y = 2e^{-x} + x$ and $y = \frac{1}{2}e^x$ on $[0, 1]$:**
   $$A = \int_0^1 \left(2e^{-x} + x - \frac{1}{2}e^x\right)dx = 3 - \frac{2}{e} - \frac{e}{2} \approx 0.9051$$

2. **region enclosed by $y = 2 - x^2$ and $y = -x$:**
   intersections: $2 - x^2 = -x \implies (x - 2)(x + 1) = 0 \implies x = -1, 2$:
   $$A = \int_{-1}^{2} (2 - x^2 + x)\,dx = \frac{9}{2}$$

3. **horizontal integration — $x = 12y^2 - 12y^3$ and $x = 2y^2 - 2y$ on $[0, 1]$:**
   $$A = \int_0^1 \left[(12y^2 - 12y^3) - (2y^2 - 2y)\right]dy = \frac{4}{3}$$

4. **two ways — region bounded by $y = x^2$, $x + y = 2$, and the $x$-axis ($x \ge 0$):**
   - in $y$: $\int_0^1 ((2 - y) - \sqrt{y})\,dy = \frac{5}{6}$
   - in $x$: $\int_0^1 x^2\,dx + \int_1^2 (2 - x)\,dx = \frac{1}{3} + \frac{1}{2} = \frac{5}{6}$

---

## volumes by cross-sections and the disk method

for a solid with integrable cross-sectional area $A(x)$ on $[a, b]$:

$$
V = \int_a^b A(x)\,dx
$$

for a solid of revolution with disk radius $R(x)$ about a horizontal axis (or $R(y)$ about a vertical axis):

$$
V = \int_a^b \pi [R(x)]^2\,dx, \qquad V = \int_c^d \pi [R(y)]^2\,dy
$$

**worked examples:**

1. **$y = \sqrt{x}$ ($0 \le x \le 4$) revolved about the $x$-axis:**
   $$V = \int_0^4 \pi (\sqrt{x})^2\,dx = \pi \left[\frac{x^2}{2}\right]_0^4 = 8\pi$$

2. **$y = \sqrt{x}$, $y = 1$, $x = 4$ revolved about the shifted line $y = 1$:**
   radius $R(x) = \sqrt{x} - 1$ for $x \in [1, 4]$:
   $$V = \int_1^4 \pi (\sqrt{x} - 1)^2\,dx = \frac{7\pi}{6}$$

3. **$x = 2/y$ ($1 \le y \le 4$) revolved about the $y$-axis:**
   $$V = \int_1^4 \pi \left(\frac{2}{y}\right)^2 dy = 4\pi \left[-\frac{1}{y}\right]_1^4 = 3\pi$$

4. **$x = y^2 + 1$ and $x = 3$ revolved about the line $x = 3$:**
   intersections: $y^2 + 1 = 3 \implies y = \pm\sqrt{2}$, radius $R(y) = 3 - (y^2 + 1) = 2 - y^2$:
   $$V = \int_{-\sqrt{2}}^{\sqrt{2}} \pi (2 - y^2)^2\,dy = 2\pi \int_0^{\sqrt{2}} (4 - 4y^2 + y^4)\,dy = \frac{64\sqrt{2}\,\pi}{15}$$
