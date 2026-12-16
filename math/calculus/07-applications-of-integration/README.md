# applications of integration: symmetry, areas, and disk volumes

half-angle trig integrals, even/odd symmetry on $[-a, a]$, areas between curves (in $x$ and $y$), and volumes of revolution via the disk method.

[verification script](./src/applications_of_integration.py) | [plot script](./src/plot_applications_int.py)

---

## half-angle integrals and symmetry

$$
\int \sin^2 x\,dx = \frac{x}{2} - \frac{\sin(2x)}{4} + C,
\qquad
\int \cos^2 x\,dx = \frac{x}{2} + \frac{\sin(2x)}{4} + C
$$

on a symmetric interval $[-a, a]$:

- **even** ($f(-x) = f(x)$): $\int_{-a}^{a} f(x)\,dx = 2\int_0^a f(x)\,dx$
- **odd** ($f(-x) = -f(x)$): $\int_{-a}^{a} f(x)\,dx = 0$

$$
\int_{-2}^{2} (x^4 - 4x^2 + 6)\,dx = 2\int_0^2 (x^4 - 4x^2 + 6)\,dx = \frac{232}{15}
$$

---

## area between curves & volumes of revolution

![area between curves and disk method 3d solid](./assets/areas_and_disk_volumes.png)

### area between curves

$$
A = \int_a^b \left[f(x) - g(x)\right]dx
\qquad \text{or} \qquad
A = \int_c^d \left[x_{\text{right}}(y) - x_{\text{left}}(y)\right]dy
$$

| region | setup | area |
| :--- | :--- | :--- |
| $y = 2e^{-x} + x$ and $y = \frac{1}{2}e^x$ on $[0, 1]$ | $\int_0^1 (2e^{-x} + x - \frac{1}{2}e^x)\,dx$ | $3 - \dfrac{2}{e} - \dfrac{e}{2} \approx 0.9051$ |
| $y = 2 - x^2$ and $y = -x$ | intersections $x = -1, 2$; $\int_{-1}^2 (2 - x^2 + x)\,dx$ | $\dfrac{9}{2}$ |
| $x = 12y^2 - 12y^3$ and $x = 2y^2 - 2y$ on $[0, 1]$ | horizontal strips in $dy$ | $\dfrac{4}{3}$ |
| $y = x^2$, $x + y = 2$, $x$-axis ($x \ge 0$) | $\int_0^1 ((2 - y) - \sqrt{y})\,dy$ | $\dfrac{5}{6}$ |

### volumes by disks

revolving a region with radius $R$ about an axis gives circular cross-sections of area $\pi R^2$:

$$
V = \int_a^b \pi [R(x)]^2\,dx
\qquad \text{or} \qquad
V = \int_c^d \pi [R(y)]^2\,dy
$$

| solid | radius & limits | volume |
| :--- | :--- | :--- |
| $y = \sqrt{x}$ ($0 \le x \le 4$) about $x$-axis | $R(x) = \sqrt{x}$ | $8\pi$ |
| $y = \sqrt{x}$, $y = 1$, $x = 4$ about $y = 1$ | $R(x) = \sqrt{x} - 1$, $x \in [1, 4]$ | $\dfrac{7\pi}{6}$ |
| $x = 2/y$ ($1 \le y \le 4$) about $y$-axis | $R(y) = 2/y$ | $3\pi$ |
| $x = y^2 + 1$ and $x = 3$ about $x = 3$ | $R(y) = 2 - y^2$, $y \in [-\sqrt{2}, \sqrt{2}]$ | $\dfrac{64\sqrt{2}\,\pi}{15}$ |
