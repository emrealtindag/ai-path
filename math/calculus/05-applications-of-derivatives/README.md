# applications of derivatives, curve sketching, and l'hopital's rule

extrema on closed intervals, mean value theorem, first and second derivative tests, curve sketching, and l'hopital's rule.

[verification script](./src/applications_of_derivatives.py) | [plot script](./src/plot_applications.py)

---

## extrema and the mean value theorem

a continuous function on $[a, b]$ achieves both an absolute max and an absolute min — either at a critical point ($f'(c) = 0$ or undefined) or at an endpoint $a, b$.

by the **mean value theorem (mvt)**, if $f$ is continuous on $[a, b]$ and differentiable on $(a, b)$, there is a point $c \in (a, b)$ whose tangent is parallel to the secant line:

$$
f'(c) = \frac{f(b) - f(a)}{b - a}
$$

![mean value theorem and closed-interval extrema](./assets/mvt_and_extrema.png)

- **$f(x) = x^2$ on $[0, 2]$:** $2c = \frac{4 - 0}{2 - 0} = 2 \implies c = 1$.
- **$f(x) = 10x(2 - \ln x)$ on $[1, e^2]$:** $f'(x) = 10 - 10\ln x = 0 \implies x = e$. checking endpoints and $e$ gives $f(1) = 20$, $f(e) = 10e$ (abs max), $f(e^2) = 0$ (abs min).
- **$f(x) = (x^2 - 3)e^x$:** $f'(x) = e^x(x + 3)(x - 1) = 0$ gives a local max at $x = -3$ and a local min at $x = 1$.
- **watch out:** $f'(c) = 0$ does not guarantee an extremum ($y = x^3$ at $0$), and $f''(c) = 0$ does not guarantee an inflection point ($y = x^4$ at $0$).

---

## curve sketching gallery

![curve sketching examples](./assets/curve_sketching_gallery.png)

| function | first derivative $f'(x)$ | second derivative $f''(x)$ | key features |
| :--- | :--- | :--- | :--- |
| $\dfrac{(x+1)^2}{1+x^2}$ | $\dfrac{2(1 - x^2)}{(1 + x^2)^2}$ | $\dfrac{4x(x^2 - 3)}{(1 + x^2)^3}$ | min $(-1,0)$, max $(1,2)$, inflection $0, \pm\sqrt{3}$, HA $y=1$ |
| $\dfrac{x^2 + 4}{2x}$ | $\dfrac{x^2 - 4}{2x^2}$ | $\dfrac{4}{x^3}$ | local max $(-2,-2)$, local min $(2,2)$, VA $x=0$, oblique $y=x/2$ |
| $e^{2/x}$ | $-\dfrac{2e^{2/x}}{x^2}$ | $\dfrac{4e^{2/x}(1 + x)}{x^4}$ | decreasing on each branch, inflection $(-1, e^{-2})$, HA $y=1$, VA $x=0^+$ |

---

## l'hopital's rule and indeterminate forms

for $0/0$ or $\infty/\infty$, differentiate top and bottom separately. for $0 \cdot \infty$, rewrite as $f / (1/g)$; for $\infty - \infty$, combine over a common denominator.

$$
\lim_{x \to 0} \frac{3x - \sin x}{x} = \lim_{x \to 0}(3 - \cos x) = 2,
\qquad
\lim_{x \to 0} \frac{\sqrt{1 + x} - 1}{x} = \frac{1}{2}
$$

$$
\lim_{x \to 0} \frac{\sqrt{1 + x} - 1 - x/2}{x^2} = -\frac{1}{8},
\qquad
\lim_{x \to 0} \frac{x - \sin x}{x^3} = \lim_{x \to 0} \frac{1 - \cos x}{3x^2} = \frac{1}{6}
$$

$$
\lim_{x \to \infty} x\sin\!\left(\frac{1}{x}\right) = 1,
\qquad
\lim_{x \to 0^+} \sqrt{x}\ln x = 0,
\qquad
\lim_{x \to 0} \left(\frac{1}{\sin x} - \frac{1}{x}\right) = 0
$$
