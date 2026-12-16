# functions, trigonometry, inverses, and transcendentals

notes on domains, piecewise functions, trig identities, small-angle bounds, inverse functions, and the limit definition of $e$.

[verification script](./src/functions_and_transcendentals.py) | [plot script](./src/plot_functions.py)

---

## domain, range, and piecewise functions

a function $f: D \to Y$ maps every input $x \in D$ to a single output $f(x)$. a graph represents a function of $x$ if every vertical line crosses it at most once (so $x^2 + y^2 = 1$ is not a function, while $y = \sqrt{1 - x^2}$ is).

$$
|x| =
\begin{cases}
x, & x \ge 0 \\
-x, & x < 0
\end{cases}
$$

when combining two functions $f$ and $g$, the domain of $f \pm g$ and $fg$ is $D(f) \cap D(g)$. for $f / g$, also drop any $x$ where $g(x) = 0$.

- $h(x) = \sqrt{x} + \sqrt{1 - x}$ needs $x \ge 0$ and $1 - x \ge 0$, so $D(h) = [0, 1]$.
- $f(x) = x + 2 + \frac{1}{x - 2}$ fails only at $x = 2$, so $D(f) = \mathbb{R} \setminus \{2\}$.

---

## unit circle and trigonometric identities

angles are in radians ($s = r\theta$, $\pi \text{ rad} = 180^\circ$).

![unit circle and arcsin reflection](./assets/unit_circle_and_inverses.png)

| identity group | formulas |
| :--- | :--- |
| pythagorean | $\cos^2\theta + \sin^2\theta = 1$, $1 + \tan^2\theta = \sec^2\theta$, $1 + \cot^2\theta = \csc^2\theta$ |
| addition | $\cos(A + B) = \cos A\cos B - \sin A\sin B$, $\sin(A + B) = \sin A\cos B + \cos A\sin B$ |
| double-angle | $\cos 2\theta = \cos^2\theta - \sin^2\theta = 1 - 2\sin^2\theta$, $\sin 2\theta = 2\sin\theta\cos\theta$ |
| half-angle | $\cos^2\theta = \dfrac{1 + \cos 2\theta}{2}$, $\sin^2\theta = \dfrac{1 - \cos 2\theta}{2}$ |

### worked example: $\sin(7\pi/12)$

$$
\sin\!\left(\frac{7\pi}{12}\right) = \sin\!\left(\frac{\pi}{4} + \frac{\pi}{3}\right) = \frac{\sqrt{2}}{2}\cdot\frac{1}{2} + \frac{\sqrt{2}}{2}\cdot\frac{\sqrt{3}}{2} = \frac{\sqrt{2} + \sqrt{6}}{4}
$$

---

## small-angle bounds and the number $e$

on the unit circle, the straight chord between $(1, 0)$ and $(\cos\theta, \sin\theta)$ is shorter than the arc length $|\theta|$, which gives:

$$
-|\theta| \le \sin\theta \le |\theta|
\qquad \text{and} \qquad
-|\theta| \le 1 - \cos\theta \le |\theta|
$$

the base $e$ is the unique number where $y = e^x$ crosses $(0, 1)$ with slope $1$, and also equals the limit:

$$
e = \lim_{x \to \infty} \left(1 + \frac{1}{x}\right)^x \approx 2.718281828
$$

![special trig inequality and euler limit](./assets/trig_and_euler_limit.png)

---

## inverse functions and logarithms

a function has an inverse $f^{-1}$ when it is one-to-one (passes the horizontal line test).

- **logarithms:** $y = \log_a x \iff a^y = x$, domain $(0, \infty)$, range $(-\infty, \infty)$.
- **inverse trig ranges:** $\arcsin x \in [-\pi/2, \pi/2]$ and $\arccos x \in [0, \pi]$ for $x \in [-1, 1]$.
  - $\arcsin(\sqrt{3}/2) = \pi/3$
  - $\arccos(-1/2) = 2\pi/3$
