# limits, continuity, ivt, and asymptotes

algebraic and trigonometric limits, continuity, intermediate value theorem root proofs, and vertical/horizontal asymptotes.

[verification script](./src/limits_and_continuity.py) | [plot script](./src/plot_limits.py)

---

## algebraic and trigonometric limits

when plugging in $x = a$ gives $0/0$, simplify first by factoring, rationalizing with the conjugate, or rewriting with $\lim_{u \to 0} \frac{\sin u}{u} = 1$.

![removable discontinuity and sin u over u limit](./assets/limits_and_removable_hole.png)

### rationalizing a square root

$$
\lim_{h \to 0} \frac{\sqrt{5h + 4} - 2}{h}
= \lim_{h \to 0} \frac{(5h + 4) - 4}{h\left(\sqrt{5h + 4} + 2\right)}
= \lim_{h \to 0} \frac{5}{\sqrt{5h + 4} + 2}
= \frac{5}{4}
$$

### factoring rational expressions

$$
\lim_{x \to -3} \frac{x + 3}{x^2 + 4x + 3}
= \lim_{x \to -3} \frac{x + 3}{(x + 3)(x + 1)}
= -\frac{1}{2}
$$

$$
\lim_{x \to 2} \frac{x^3 - 8}{x^4 - 16}
= \lim_{x \to 2} \frac{(x - 2)(x^2 + 2x + 4)}{(x - 2)(x + 2)(x^2 + 4)}
= \frac{12}{32}
= \frac{3}{8}
$$

### combining fractions and conjugate + factoring

$$
\lim_{x \to 0} \frac{\frac{1}{x - 1} + \frac{1}{x + 1}}{x}
= \lim_{x \to 0} \frac{2x}{x(x - 1)(x + 1)}
= -2
$$

$$
\lim_{x \to 1} \frac{\sqrt{x} - x^2}{1 - \sqrt{x}}
= \lim_{x \to 1} \frac{(\sqrt{x} - x^2)(1 + \sqrt{x})}{1 - x}
= 3
$$

### trigonometric limits

$$
\lim_{x \to 0} \frac{x - x\cos x}{\sin^2(3x)} = 0,
\qquad
\lim_{t \to 0} \frac{\sin(1 - \cos t)}{1 - \cos t} = 1
$$

---

## continuity and the intermediate value theorem

$f$ is continuous at an interior point $c$ if:

$$
\lim_{x \to c} f(x) = f(c)
$$

differentiability implies continuity, but not the other way around ($|x|$ is continuous at $0$ yet has a sharp corner there).

by the **intermediate value theorem (ivt)**, if $f$ is continuous on $[a, b]$ and changes sign between $f(a)$ and $f(b)$, there must be at least one root $c \in (a, b)$ with $f(c) = 0$.

- **$x^3 - x - 1 = 0$ on $[1, 2]$:** $f(1) = -1 < 0$ and $f(2) = 5 > 0 \implies$ root at $c \approx 1.3247$.
- **$\sqrt{2x + 5} = 4 - x^2$ on $[0, 2]$:** let $f(x) = \sqrt{2x + 5} - 4 + x^2$; $f(0) = \sqrt{5} - 4 < 0$ and $f(2) = 3 > 0 \implies$ root at $c \approx 1.1408$.

---

## vertical and horizontal asymptotes

![ivt root and asymptotes](./assets/ivt_and_asymptotes.png)

- **vertical asymptote $x = a$:** at least one one-sided limit at $a$ goes to $\pm\infty$.
- **horizontal asymptote $y = L$:** $\lim_{x \to \infty} f(x) = L$ or $\lim_{x \to -\infty} f(x) = L$.

for $y = \frac{x + 3}{x + 2}$:

$$
\lim_{x \to -2^+} \frac{x + 3}{x + 2} = +\infty,
\qquad
\lim_{x \to -2^-} \frac{x + 3}{x + 2} = -\infty,
\qquad
\lim_{x \to \pm\infty} \frac{1 + 3/x}{1 + 2/x} = 1
$$

so $x = -2$ is a vertical asymptote and $y = 1$ is a horizontal asymptote. similarly, $f(x) = -\frac{8}{x^2 - 4}$ has vertical asymptotes at $x = \pm 2$ and horizontal asymptote $y = 0$.
