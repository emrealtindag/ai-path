# limits, continuity, intermediate value theorem, and asymptotes

derivations, algebraic limit evaluations, continuity criteria, intermediate value theorem (ivt) existence proofs, and horizontal/vertical asymptote analysis

[runnable script: src/limits_and_continuity.py](./src/limits_and_continuity.py) | [plot script: src/plot_limits.py](./src/plot_limits.py)

![ivt root and asymptotes](./assets/ivt_and_asymptotes.png)

---

## algebraic and trigonometric limits

when direct substitution yields the indeterminate form $0/0$, simplify by factoring, combining fractions, or multiplying by the conjugate before taking the limit.

**worked examples:**

1. **rationalizing a square root:**
   $$\lim_{h \to 0} \frac{\sqrt{5h + 4} - 2}{h} = \lim_{h \to 0} \frac{(5h + 4) - 4}{h(\sqrt{5h + 4} + 2)} = \lim_{h \to 0} \frac{5}{\sqrt{5h + 4} + 2} = \frac{5}{4}$$

2. **factoring rational expressions:**
   $$\lim_{x \to -3} \frac{x + 3}{x^2 + 4x + 3} = \lim_{x \to -3} \frac{x + 3}{(x + 3)(x + 1)} = -\frac{1}{2}$$

   $$\lim_{x \to 2} \frac{x^3 - 8}{x^4 - 16} = \lim_{x \to 2} \frac{(x - 2)(x^2 + 2x + 4)}{(x - 2)(x + 2)(x^2 + 4)} = \frac{12}{32} = \frac{3}{8}$$

3. **combining fractions:**
   $$\lim_{x \to 0} \frac{\frac{1}{x - 1} + \frac{1}{x + 1}}{x} = \lim_{x \to 0} \frac{2x}{x(x - 1)(x + 1)} = -2$$

4. **conjugate + factoring:**
   $$\lim_{x \to 1} \frac{\sqrt{x} - x^2}{1 - \sqrt{x}} = \lim_{x \to 1} \frac{(\sqrt{x} - x^2)(1 + \sqrt{x})}{1 - x} = 3$$

5. **trigonometric limits using $\lim_{u \to 0} \frac{\sin u}{u} = 1$:**
   $$\lim_{x \to 0} \frac{x - x\cos x}{\sin^2(3x)} = \lim_{x \to 0} \frac{x(1 - \cos x)}{\sin^2(3x)} = 0, \qquad \lim_{t \to 0} \frac{\sin(1 - \cos t)}{1 - \cos t} = 1$$

---

## continuity and the intermediate value theorem

a function $f$ is continuous at an interior point $c$ of its domain if:

$$
\lim_{x \to c} f(x) = f(c)
$$

at endpoints $a, b$ of $[a, b]$, continuity requires $\lim_{x \to a^+} f(x) = f(a)$ and $\lim_{x \to b^-} f(x) = f(b)$.

**theorem (differentiability implies continuity):** if $f$ has a derivative at $x = c$, then $f$ is continuous at $x = c$. the converse is false (e.g., $f(x) = |x|$ at $x = 0$ is continuous but has a corner).

**intermediate value theorem (ivt):** if $f$ is continuous on $[a, b]$ and $y_0$ lies between $f(a)$ and $f(b)$, then there exists at least one $c \in [a, b]$ such that $f(c) = y_0$.

### worked ivt root existence proofs

- **prove $x^3 - x - 1 = 0$ has a root in $[1, 2]$:**
  let $f(x) = x^3 - x - 1$ (continuous on $[1, 2]$). since $f(1) = -1 < 0$ and $f(2) = 5 > 0$, by ivt there exists $c \in [1, 2]$ with $f(c) = 0$ ($c \approx 1.3247$).
- **prove $\sqrt{2x + 5} = 4 - x^2$ has a solution in $[0, 2]$:**
  let $f(x) = \sqrt{2x + 5} - 4 + x^2$ (continuous on $[0, 2]$). $f(0) = \sqrt{5} - 4 < 0$ and $f(2) = 3 > 0$, so by ivt there exists $c \in [0, 2]$ with $f(c) = 0$ ($c \approx 1.1408$).

---

## vertical and horizontal asymptotes

- **vertical asymptote $x = a$:** $\lim_{x \to a^+} f(x) = \pm\infty$ or $\lim_{x \to a^-} f(x) = \pm\infty$.
- **horizontal asymptote $y = L$:** $\lim_{x \to \infty} f(x) = L$ or $\lim_{x \to -\infty} f(x) = L$.

**worked examples:**

- $y = \frac{x + 3}{x + 2}$:
  - as $x \to -2^+$, $y \to +\infty$; as $x \to -2^-$, $y \to -\infty$ $\implies$ vertical asymptote $x = -2$.
  - $\lim_{x \to \pm\infty} \frac{1 + 3/x}{1 + 2/x} = 1$ $\implies$ horizontal asymptote $y = 1$.
- $f(x) = -\frac{8}{x^2 - 4} = -\frac{8}{(x - 2)(x + 2)}$:
  - vertical asymptotes at $x = 2$ and $x = -2$; horizontal asymptote $y = 0$.
