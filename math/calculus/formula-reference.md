# calculus formula reference

quick-reference sheet for algebra, trigonometric identities, differentiation rules, and basic integration formulas

---

## algebra & exponents

- $(a \pm b)^2 = a^2 \pm 2ab + b^2$, $\qquad a^2 - b^2 = (a - b)(a + b)$
- $a^m a^n = a^{m+n}$, $\qquad \frac{a^m}{a^n} = a^{m-n}$, $\qquad (a^m)^n = a^{mn}$, $\qquad a^0 = 1$, $\qquad a^{-m} = \frac{1}{a^m}$

---

## trigonometric identities

- $\tan x = \frac{\sin x}{\cos x}$, $\quad \cot x = \frac{\cos x}{\sin x}$, $\quad \sec x = \frac{1}{\cos x}$, $\quad \csc x = \frac{1}{\sin x}$
- $\sin^2 x + \cos^2 x = 1$, $\quad 1 + \tan^2 x = \sec^2 x$, $\quad 1 + \cot^2 x = \csc^2 x$
- $\sin^2 x = \frac{1 - \cos(2x)}{2}$, $\qquad \cos^2 x = \frac{1 + \cos(2x)}{2}$

---

## differentiation rules

### general rules

| rule | formula |
| :--- | :--- |
| constant | $\frac{d}{dx}(c) = 0$ |
| sum / difference | $\frac{d}{dx}(u \pm v) = u' \pm v'$ |
| product | $\frac{d}{dx}(uv) = u v' + v u'$ |
| quotient | $\frac{d}{dx}\left(\frac{u}{v}\right) = \frac{v u' - u v'}{v^2}$ |
| power | $\frac{d}{dx}(x^n) = n x^{n-1}$ |
| chain | $\frac{d}{dx} f(g(x)) = f'(g(x)) g'(x)$ |

### elementary functions

- $(\sin x)' = \cos x$, $\quad (\cos x)' = -\sin x$, $\quad (\tan x)' = \sec^2 x$
- $(\cot x)' = -\csc^2 x$, $\quad (\sec x)' = \sec x \tan x$, $\quad (\csc x)' = -\csc x \cot x$
- $(e^x)' = e^x$, $\quad (a^x)' = a^x \ln a$, $\quad (\ln x)' = \frac{1}{x}$, $\quad (\log_a x)' = \frac{1}{x \ln a}$
- $(\arcsin x)' = \frac{1}{\sqrt{1 - x^2}}$, $\quad (\arccos x)' = -\frac{1}{\sqrt{1 - x^2}}$, $\quad (\arctan x)' = \frac{1}{1 + x^2}$
- $(\operatorname{arccot} x)' = -\frac{1}{1 + x^2}$, $\quad (\operatorname{arcsec} x)' = \frac{1}{|x|\sqrt{x^2 - 1}}$, $\quad (\operatorname{arccsc} x)' = -\frac{1}{|x|\sqrt{x^2 - 1}}$

---

## basic integration formulas

1. $\int k\,dx = kx + C$
2. $\int x^n\,dx = \frac{x^{n+1}}{n + 1} + C \quad (n \ne -1)$
3. $\int \frac{dx}{x} = \ln|x| + C$
4. $\int e^x\,dx = e^x + C$
5. $\int a^x\,dx = \frac{a^x}{\ln a} + C \quad (a > 0, a \ne 1)$
6. $\int \sin x\,dx = -\cos x + C$
7. $\int \cos x\,dx = \sin x + C$
8. $\int \sec^2 x\,dx = \tan x + C$
9. $\int \csc^2 x\,dx = -\cot x + C$
10. $\int \sec x \tan x\,dx = \sec x + C$
11. $\int \csc x \cot x\,dx = -\csc x + C$
12. $\int \frac{1}{\sqrt{1 - x^2}}\,dx = \arcsin x + C$
13. $\int -\frac{1}{\sqrt{1 - x^2}}\,dx = \arccos x + C$
14. $\int \frac{1}{1 + x^2}\,dx = \arctan x + C$
