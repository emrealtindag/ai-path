# positive definite matrices and cholesky decomposition

handwritten notes, equivalent tests, quadratic-form geometry, and from-scratch cholesky verification ($A = L L^T$) for symmetric positive definite matrices

[download notes pdf](./positive-definite-matrices.pdf) | [runnable script: src/positive_definite.py](./src/positive_definite.py)

---

## definition and the four equivalent tests

a symmetric matrix $A \in \mathbb{R}^{n \times n}$ ($A = A^T$) is **positive definite** ($A \succ 0$) if for every nonzero vector $x \in \mathbb{R}^n \setminus \{0\}$:

$$
x^T A x > 0
$$

if $x^T A x \ge 0$ (equivalently $\lambda_i \ge 0$), $A$ is **positive semidefinite** ($A \succeq 0$). for a symmetric matrix $A$, the following four conditions are all equivalent to $A \succ 0$:

| test | condition |
| :--- | :--- |
| eigenvalues | all eigenvalues are strictly positive: $\lambda_1 > 0, \lambda_2 > 0, \dots, \lambda_n > 0$ |
| elimination pivots | all pivots from gaussian elimination (without row swaps) are positive: $d_1 > 0, \dots, d_n > 0$ |
| sylvester's criterion | all leading principal minors are positive: $\det(A_1) > 0, \det(A_2) > 0, \dots, \det(A_n) > 0$ |
| cholesky decomposition | $A = L L^T$ exists with a lower triangular $L$ having strictly positive diagonal entries |

![positive definite bowl vs indefinite saddle](./assets/positive_definite_surface.png)

![positive definite matrices notes](./assets/page-01.png)

---

## worked example and computational verification

for $A = \begin{bmatrix} 2 & -1 \\ -1 & 2 \end{bmatrix}$, expanding the quadratic form gives:

$$
x^T A x = 2 x_1^2 - 2 x_1 x_2 + 2 x_2^2 = (x_1 - x_2)^2 + x_1^2 + x_2^2 > 0 \quad (x \neq 0)
$$

with leading principal minors $\det(A_1) = 2 > 0$ and $\det(A_2) = 2(2) - (-1)(-1) = 3 > 0$, eigenvalues $\lambda = \{1, 3\}$, pivots $\{2, 1.5\}$, and cholesky factor $L$ satisfying $L L^T = A$.

```python
A = np.array([
    [2.0, -1.0],
    [-1.0, 2.0]
])

eigvals = np.linalg.eigvalsh(A)
pivots = elimination_pivots(A)
minors = leading_principal_minors(A)
L = cholesky_from_scratch(A)

print("1. eigenvalues:", np.round(eigvals, 4), "| all > 0:", bool(np.all(eigvals > 0)))
print("2. pivots:", np.round(pivots, 4), "| all > 0:", bool(np.all(pivots > 0)))
print("3. leading minors:", np.round(minors, 4), "| all > 0:", bool(np.all(minors > 0)))
print("4. cholesky L:\n", np.round(L, 4))
print("   L @ L^T == A:", np.allclose(L @ L.T, A))
```

```text
symmetric: True
1. eigenvalues: [1. 3.] | all > 0: True
2. pivots: [2.  1.5] | all > 0: True
3. leading minors: [2. 3.] | all > 0: True
4. cholesky L:
 [[ 1.4142  0.    ]
 [-0.7071  1.2247]]
   L @ L^T == A: True
quadratic form min over 500 nonzero samples: 0.005642
psd eigenvalues: [0. 2.]
indefinite eigenvalues: [-1.  3.]
```

---

## real-world and robotics applications

- **kalman filter, ekf and ukf covariance matrices**: every state covariance matrix $P$ must remain symmetric positive definite ($P \succ 0$) so variances are positive. unscented kalman filters (ukf) take the cholesky factor $P = L L^T$ at every time step to generate sigma points around the state estimate.
- **lqr and mpc cost functions**: in optimal flight control, the quadratic cost $J = \int (x^T Q x + u^T R u)\,dt$ requires $Q \succeq 0$ and $R \succ 0$ so the optimization landscape is a convex bowl with a unique stabilizing feedback gain.
- **convex optimization and hessian tests**: a smooth function $f(x)$ is strictly locally convex at a stationary point whenever its hessian matrix $H = \nabla^2 f(x)$ is positive definite ($H \succ 0$), guaranteeing a strict local minimum.
