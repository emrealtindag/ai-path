# applications of derivatives, curve sketching, and l'hopital's rule

derivations and verifications for absolute/local extrema, mean value theorem, first and second derivative tests, concavity, inflection points, complete curve sketching, and l'hopital's rule for indeterminate forms

[runnable script: src/applications_of_derivatives.py](./src/applications_of_derivatives.py) | [plot script: src/plot_applications.py](./src/plot_applications.py)

![curve sketching examples](./assets/curve_sketching_gallery.png)

---

## extreme value theorem and critical points

- **extreme value theorem:** a continuous function $f$ on a closed interval $[a, b]$ attains both an absolute maximum and an absolute minimum on $[a, b]$.
- **critical point:** an interior point $c$ where $f'(c) = 0$ or $f'(c)$ is undefined.
- **closed-interval method:** evaluate $f$ at all critical points in $(a, b)$ and at the endpoints $a, b$; pick the largest and smallest values.

**worked examples:**

- $f(x) = x^2$ on $[-2, 1]$: critical point $x = 0$ gives $f(0) = 0$ (abs min); endpoints give $f(-2) = 4$ (abs max), $f(1) = 1$.
- $f(x) = 10x(2 - \ln x)$ on $[1, e^2]$:
  $$f'(x) = 10(2 - \ln x) - 10 = 10 - 10\ln x = 0 \implies x = e$$
  values: $f(1) = 20$, $f(e) = 10e \approx 27.18$ (abs max), $f(e^2) = 0$ (abs min).
- critical points without extrema: $y = x^3$ ($f'(0) = 0$) and $y = x^{1/3}$ ($f'(0)$ undefined) both have no local extremum at $x = 0$.

---

## mean value theorem and derivative tests

**mean value theorem (mvt):** if $f$ is continuous on $[a, b]$ and differentiable on $(a, b)$, there exists $c \in (a, b)$ with:

$$
f'(c) = \frac{f(b) - f(a)}{b - a}
$$

example: $f(x) = x^2$ on $[0, 2]$ gives $2c = \frac{4 - 0}{2 - 0} = 2 \implies c = 1$.

- **corollary 1:** $f'(x) = 0$ on $(a, b) \implies f(x) = C$.
- **corollary 2:** $f'(x) = g'(x)$ on $(a, b) \implies f(x) = g(x) + C$.

### first & second derivative tests

- **monotonicity:** $f' > 0$ increasing, $f' < 0$ decreasing.
  - example: $f(x) = (x^2 - 3)e^x \implies f'(x) = e^x(x^2 + 2x - 3) = e^x(x + 3)(x - 1)$. critical points $x = -3$ (local max) and $x = 1$ (local min).
- **concavity & inflection:** $f'' > 0$ concave up, $f'' < 0$ concave down. an inflection point requires a **sign change** in $f''$ ($y = x^4$ has $y''(0) = 0$ with no inflection, while $y = x^{1/3}$ changes concavity at $0$ even though $y''(0)$ does not exist).
- **second derivative test:** if $f'(c) = 0$, then $f''(c) < 0 \implies$ local max; $f''(c) > 0 \implies$ local min; $f''(c) = 0 \implies$ inconclusive.

---

## complete curve sketching examples

1. **$f(x) = \frac{(x + 1)^2}{1 + x^2}$:**
   - $f'(x) = \frac{2(1 - x^2)}{(1 + x^2)^2}$ $\implies$ local min at $(-1, 0)$, local max at $(1, 2)$.
   - $f''(x) = \frac{4x(x^2 - 3)}{(1 + x^2)^3}$ $\implies$ inflection points at $x = -\sqrt{3}, 0, \sqrt{3}$.
   - horizontal asymptote: $\lim_{x \to \pm\infty} f(x) = 1$.

2. **$f(x) = \frac{x^2 + 4}{2x} = \frac{x}{2} + \frac{2}{x}$:**
   - odd function; vertical asymptote $x = 0$; oblique asymptote $y = x/2$.
   - $f'(x) = \frac{x^2 - 4}{2x^2} \implies$ local max at $(-2, -2)$, local min at $(2, 2)$.
   - $f''(x) = \frac{4}{x^3} \implies$ concave down on $(-\infty, 0)$, concave up on $(0, \infty)$.

3. **$f(x) = e^{2/x}$:**
   - $f'(x) = -\frac{2e^{2/x}}{x^2} < 0$ everywhere on $\mathbb{R} \setminus \{0\}$ (strictly decreasing on each branch).
   - $f''(x) = \frac{4e^{2/x}(1 + x)}{x^4} \implies$ inflection point at $(-1, e^{-2})$.
   - horizontal asymptote $y = 1$; vertical asymptote $x = 0$ from the right ($\lim_{x \to 0^+} e^{2/x} = +\infty$, $\lim_{x \to 0^-} e^{2/x} = 0$).

---

## l'hopital's rule and indeterminate forms

for $0/0$ or $\infty/\infty$, $\lim \frac{f(x)}{g(x)} = \lim \frac{f'(x)}{g'(x)}$ when the right-hand limit exists. rewrite $0 \cdot \infty$ as $f / (1/g)$ and $\infty - \infty$ via a common denominator.

**worked examples:**

- $\lim_{x \to 0} \frac{3x - \sin x}{x} = \lim_{x \to 0} (3 - \cos x) = 2$
- $\lim_{x \to 0} \frac{\sqrt{1 + x} - 1}{x} = \frac{1}{2}$, $\qquad \lim_{x \to 0} \frac{\sqrt{1 + x} - 1 - x/2}{x^2} = -\frac{1}{8}$
- $\lim_{x \to 0} \frac{x - \sin x}{x^3} = \lim_{x \to 0} \frac{1 - \cos x}{3x^2} = \lim_{x \to 0} \frac{\sin x}{6x} = \frac{1}{6}$
- $\lim_{x \to \infty} x \sin(1/x) = \lim_{x \to \infty} \frac{\sin(1/x)}{1/x} = 1$
- $\lim_{x \to 0^+} \sqrt{x}\ln x = \lim_{x \to 0^+} \frac{\ln x}{x^{-1/2}} = \lim_{x \to 0^+} (-2\sqrt{x}) = 0$
- $\lim_{x \to 0} \left(\frac{1}{\sin x} - \frac{1}{x}\right) = \lim_{x \to 0} \frac{x - \sin x}{x\sin x} = 0$
