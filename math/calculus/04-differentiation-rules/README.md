# differentiation rules, implicit and logarithmic differentiation

power rule proof, product/quotient/chain rules, trig and inverse derivatives, implicit differentiation, and logarithmic differentiation.

[verification script](./src/differentiation_rules.py) | [plot script](./src/plot_differentiation.py)

---

## power rule proof and motion

using $z^n - x^n = (z - x)(z^{n-1} + z^{n-2}x + \dots + x^{n-1})$ for positive integer $n$:

$$
f'(x) = \lim_{z \to x} \frac{z^n - x^n}{z - x} = \lim_{z \to x} \left(z^{n-1} + z^{n-2}x + \dots + x^{n-1}\right) = n x^{n-1}
$$

for position $s = f(t)$, instantaneous velocity is $v(t) = \frac{ds}{dt}$ and speed is $|v(t)|$.

---

## core rules and chain rule

| rule | formula |
| :--- | :--- |
| product | $(uv)' = u v' + v u'$ |
| quotient | $(u / v)' = \dfrac{v u' - u v'}{v^2}$ |
| chain | $\dfrac{d}{dx} f(g(x)) = f'(g(x)) \cdot g'(x)$ |
| exponential / log | $(a^u)' = a^u (\ln a) u'$, $(\log_a u)' = \dfrac{u'}{u \ln a}$ |
| inverse function | $(f^{-1})'(b) = \dfrac{1}{f'(f^{-1}(b))}$ |

### repeated chain rule examples

$$
\frac{d}{dx}\left(e^{\cos x}\right) = -e^{\cos x}\sin x
$$

$$
\frac{d}{dt}\left(\tan(5 - \sin 2t)\right) = \sec^2(5 - \sin 2t)\cdot (-2\cos 2t)
$$

---

## implicit and logarithmic differentiation

![implicit differentiation and x^x derivative](./assets/implicit_and_log_diff.png)

### implicit differentiation on a circle

differentiate $x^2 + y^2 = 25$ with respect to $x$, treating $y$ as $y(x)$:

$$
2x + 2y y' = 0
\implies
y' = -\frac{x}{y}
\implies
\left.y'\right|_{(3, -4)} = -\frac{3}{-4} = \frac{3}{4}
$$

### logarithmic differentiation

taking $\ln$ of both sides turns products, quotients, and variable exponents into sums before differentiating.

**example 1:** $y = \dfrac{(x^2 + 1)(x + 3)^{1/2}}{x - 1}$ ($x > 1$)

$$
\ln y = \ln(x^2 + 1) + \frac{1}{2}\ln(x + 3) - \ln(x - 1)
$$

$$
y' = \frac{(x^2 + 1)(x + 3)^{1/2}}{x - 1}\left(\frac{2x}{x^2 + 1} + \frac{1}{2(x + 3)} - \frac{1}{x - 1}\right)
$$

**example 2:** $y = x^x$ ($x > 0$)

$$
\ln y = x \ln x
\implies
\frac{y'}{y} = \ln x + 1
\implies
y' = x^x (\ln x + 1)
$$
