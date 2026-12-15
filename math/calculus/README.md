# calculus

study notes, derivations, and numerical/symbolic verifications for single-variable and multivariable calculus

---

## modules

1. **[01-vector-geometry/](./01-vector-geometry/)** — 3d euclidean vectors, dot products, cross products, projections, and spatial geometry.
2. **[02-functions-and-transcendentals/](./02-functions-and-transcendentals/)** — domain/range, piecewise functions, trigonometric identities, small-angle bounds, inverse functions, and $e = \lim_{x\to\infty}(1 + 1/x)^x$.
3. **[03-limits-and-continuity/](./03-limits-and-continuity/)** — algebraic & trigonometric limits, continuity, intermediate value theorem (ivt) root proofs, and vertical/horizontal asymptotes.
4. **[04-differentiation-rules/](./04-differentiation-rules/)** — power rule proof, product/quotient/chain rules, trigonometric & inverse derivatives, implicit differentiation, and logarithmic differentiation.
5. **[05-applications-of-derivatives/](./05-applications-of-derivatives/)** — extreme value theorem, mean value theorem, first/second derivative tests, concavity, complete curve sketching, and l'hopital's rule.
6. **[06-integration-and-ftc/](./06-integration-and-ftc/)** — riemann sums, definite integral rules, fundamental theorem of calculus (parts 1 & 2), signed vs total area, and u-substitution.
7. **[07-applications-of-integration/](./07-applications-of-integration/)** — trig-identity integrals, even/odd symmetry, areas between curves (in $x$ and $y$), and volumes of revolution via the disk method.

---

## reference & verification

- **[formula-reference.md](./formula-reference.md)** — algebra, trigonometric identities, differentiation rules, and basic integration table.
- **[tests/test_calculus.py](./tests/test_calculus.py)** — automated unit tests verifying limits, ivt bisection, derivatives, extrema, riemann sums, areas, and disk volumes (`python math/calculus/tests/test_calculus.py -v`).
