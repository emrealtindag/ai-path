# functions, trigonometry, inverses, and transcendentals

study notes, algebraic identities, and computational verifications for functions, domain and range, piecewise definitions, trigonometric identities, small-angle bounds, inverse functions, and exponential/logarithmic functions

[runnable script: src/functions_and_transcendentals.py](./src/functions_and_transcendentals.py) | [plot script: src/plot_functions.py](./src/plot_functions.py)

![special trig inequality and euler limit](./assets/trig_and_euler_limit.png)

---

## functions, domain, and range

a function $f: D \to Y$ assigns a unique output $f(x) \in Y$ to each input $x \in D$.

- **domain $D(f)$:** set of all valid real inputs $x$ (avoiding division by zero and even roots of negative numbers).
- **range $R(f)$:** $\{ y \in Y \mid \exists x \in D,\; f(x) = y \}$.
- **vertical line test:** a curve in the $xy$-plane is the graph of a function of $x$ iff every vertical line intersects it at most once (e.g., $x^2 + y^2 = 1$ fails, whereas the upper semicircle $y = \sqrt{1 - x^2}$ passes).

### piecewise and absolute value functions

$$
|x| = \begin{cases} x, & x \ge 0 \\ -x, & x < 0 \end{cases}
$$

domain is $(-\infty, \infty)$ and range is $[0, \infty)$.

### combining functions

for $f$ and $g$, the algebraic combinations $(f \pm g)(x) = f(x) \pm g(x)$ and $(fg)(x) = f(x)g(x)$ have domain $D(f) \cap D(g)$. for the quotient $(f/g)(x) = f(x)/g(x)$, exclude all $x$ where $g(x) = 0$.

**worked examples:**

- $h(x) = \sqrt{x} + \sqrt{1 - x}$: requires $x \ge 0$ and $1 - x \ge 0 \implies D(h) = [0, \infty) \cap (-\infty, 1] = [0, 1]$.
- $f(x) = x + 2 + \frac{1}{x - 2}$: denominator cannot be zero $\implies D(f) = \mathbb{R} \setminus \{2\}$.

---

## trigonometric functions and identities

angles in calculus are measured in radians: $s = r\theta$, with $\pi \text{ rad} = 180^\circ$.

### fundamental identities

$$
\cos^2\theta + \sin^2\theta = 1, \qquad 1 + \tan^2\theta = \sec^2\theta, \qquad 1 + \cot^2\theta = \csc^2\theta
$$

### addition, double-angle, and half-angle formulas

$$
\cos(A + B) = \cos A \cos B - \sin A \sin B, \qquad \sin(A + B) = \sin A \cos B + \cos A \sin B
$$

$$
\cos 2\theta = \cos^2\theta - \sin^2\theta = 1 - 2\sin^2\theta = 2\cos^2\theta - 1, \qquad \sin 2\theta = 2\sin\theta\cos\theta
$$

$$
\cos^2\theta = \frac{1 + \cos 2\theta}{2}, \qquad \sin^2\theta = \frac{1 - \cos 2\theta}{2}
$$

**worked example — exact value of $\sin(7\pi/12)$:**

$$
\sin\!\left(\frac{7\pi}{12}\right) = \sin\!\left(\frac{\pi}{4} + \frac{\pi}{3}\right) = \frac{\sqrt{2}}{2}\cdot\frac{1}{2} + \frac{\sqrt{2}}{2}\cdot\frac{\sqrt{3}}{2} = \frac{\sqrt{2} + \sqrt{6}}{4}
$$

### two special trigonometric inequalities

on the unit circle, the chord length $AP = \sqrt{\sin^2\theta + (1 - \cos\theta)^2}$ is bounded by the arc length $|\theta|$, yielding:

$$
-|\theta| \le \sin\theta \le |\theta| \qquad \text{and} \qquad -|\theta| \le 1 - \cos\theta \le |\theta|
$$

these inequalities directly power the squeeze theorem proof of $\lim_{\theta\to 0}\sin\theta = 0$ and $\lim_{\theta\to 0}\cos\theta = 1$.

---

## exponential, logarithmic, and inverse functions

- **exponential functions** $f(x) = a^x$ ($a > 0, a \ne 1$): domain $(-\infty, \infty)$, range $(0, \infty)$. strictly increasing for $a > 1$ and strictly decreasing for $0 < a < 1$.
- **natural base $e$:** the unique base where $y = e^x$ crosses $(0, 1)$ with tangent slope exactly $1$, also characterized by:

$$
e = \lim_{x \to \infty} \left(1 + \frac{1}{x}\right)^x \approx 2.718281828
$$

- **one-to-one functions:** $f$ is one-to-one on $D$ iff $x_1 \ne x_2 \implies f(x_1) \ne f(x_2)$ (horizontal line test), which is required for $f^{-1}$ to exist.
- **logarithms:** $y = \log_a x \iff a^y = x$ with domain $(0, \infty)$ and range $(-\infty, \infty)$.
- **inverse trig principal domains:**
  - $\arcsin x \in [-\pi/2, \pi/2]$ for $x \in [-1, 1]$: e.g., $\arcsin(\sqrt{3}/2) = \pi/3$.
  - $\arccos x \in [0, \pi]$ for $x \in [-1, 1]$: e.g., $\arccos(-1/2) = 2\pi/3$.
