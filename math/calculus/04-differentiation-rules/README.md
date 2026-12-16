# differentiation rules, chain rule, implicit and logarithmic differentiation

derivations and computational verifications for the power rule proof, product/quotient/chain rules, trigonometric derivatives, implicit differentiation, inverse function derivatives, and logarithmic differentiation

[runnable script: src/differentiation_rules.py](./src/differentiation_rules.py) | [plot script: src/plot_differentiation.py](./src/plot_differentiation.py)

![implicit differentiation and x^x derivative](./assets/implicit_and_log_diff.png)

---

## power rule proof and motion interpretation

for positive integer $n$, factoring $z^n - x^n = (z - x)(z^{n-1} + z^{n-2}x + \dots + x^{n-1})$ gives:

$$
f'(x) = \lim_{z \to x} \frac{z^n - x^n}{z - x} = \lim_{z \to x} \left(z^{n-1} + z^{n-2}x + \dots + x^{n-1}\right) = n x^{n-1}
$$

for position $s = f(t)$, **instantaneous velocity** is $v(t) = \frac{ds}{dt}$ and **speed** is $|v(t)| = \left|\frac{ds}{dt}\right|$.

---

## core differentiation rules

- **product rule:** $(uv)' = u v' + v u'$
- **quotient rule:** $\left(\frac{u}{v}\right)' = \frac{v u' - u v'}{v^2}$
- **chain rule:** $\frac{d}{dx} f(g(x)) = f'(g(x)) \cdot g'(x)$
- **trigonometric derivatives:**
  - $(\sin x)' = \cos x$, $(\cos x)' = -\sin x$
  - $(\tan x)' = \sec^2 x$, $(\cot x)' = -\csc^2 x$
  - $(\sec x)' = \sec x \tan x$, $(\csc x)' = -\csc x \cot x$

**repeated chain rule examples:**

- $y = e^{\cos x} \implies y' = -e^{\cos x}\sin x$
- $g(t) = \tan(5 - \sin 2t) \implies g'(t) = \sec^2(5 - \sin 2t)\cdot (-2\cos 2t)$

---

## implicit differentiation

when $y$ is defined implicitly by $F(x, y) = 0$, differentiate both sides with respect to $x$ treating $y = y(x)$ via the chain rule:

- **$y^2 = x$:** $2y\frac{dy}{dx} = 1 \implies \frac{dy}{dx} = \frac{1}{2y}$.
- **tangent slope to the circle $x^2 + y^2 = 25$ at $(3, -4)$:**
  $$2x + 2y y' = 0 \implies y' = -\frac{x}{y} \implies \left.y'\right|_{(3, -4)} = -\frac{3}{-4} = \frac{3}{4}$$

---

## derivatives of inverse, exponential, and logarithmic functions

if $b = f(a)$ and $f'(a) \ne 0$, the slope of $f^{-1}$ at $b$ is the reciprocal of the slope of $f$ at $a$:

$$
\left(f^{-1}\right)'(b) = \frac{1}{f'(a)} = \frac{1}{f'(f^{-1}(b))}
$$

for general bases ($a > 0, a \ne 1$):

$$
\frac{d}{dx}\left(a^u\right) = a^u (\ln a) \frac{du}{dx}, \qquad \frac{d}{dx}\left(\log_a u\right) = \frac{1}{u \ln a}\frac{du}{dx}
$$

---

## logarithmic differentiation

taking $\ln$ of both sides turns products, quotients, and variable exponents into sums before differentiating:

### example 1: rational/radical product

$$
y = \frac{(x^2 + 1)(x + 3)^{1/2}}{x - 1} \quad (x > 1)
$$

$$
\ln y = \ln(x^2 + 1) + \frac{1}{2}\ln(x + 3) - \ln(x - 1)
$$

$$
\frac{y'}{y} = \frac{2x}{x^2 + 1} + \frac{1}{2(x + 3)} - \frac{1}{x - 1} \implies y' = \frac{(x^2 + 1)(x + 3)^{1/2}}{x - 1}\left(\frac{2x}{x^2 + 1} + \frac{1}{2(x + 3)} - \frac{1}{x - 1}\right)
$$

### example 2: variable exponent $y = x^x$ ($x > 0$)

$$
\ln y = x \ln x \implies \frac{y'}{y} = \ln x + x \cdot \frac{1}{x} = \ln x + 1 \implies y' = x^x (\ln x + 1)
$$
