# norms, eckart-young theorem, least squares and pca

handwritten notes, geometric intuition, and from-scratch numerical verifications for vector and matrix norms ($L_1, L_2, L_\infty$, frobenius, spectral, nuclear, spd weighted norm), ridge vs lasso regularization, the eckart-young low-rank theorem, four ways to solve least squares, and principal component analysis (pca)

[download notes pdf](./norms-eckart-young-and-pca.pdf) | [runnable script: src/norms_eckart_young_pca.py](./src/norms_eckart_young_pca.py)

---

## eckart-young theorem and matrix norms

for any matrix $A = U \Sigma V^T$, truncating the svd to its top $k$ singular values produces the closest rank $k$ matrix $A_k$ in spectral ($L_2$), frobenius, and nuclear norms:

$$
A_k = \sum_{i=1}^{k} \sigma_i u_i v_i^T, \qquad \lVert A - B \rVert \ge \lVert A - A_k \rVert \quad \forall\,\mathrm{rank}(B) \le k
$$

$$
\lVert A \rVert_2 = \sigma_1 = \max_{x \ne 0} \frac{\lVert A x \rVert_2}{\lVert x \rVert_2}, \qquad \lVert A \rVert_F = \sqrt{\sum_{i,j} |a_{ij}|^2} = \sqrt{\sum_i \sigma_i^2}, \qquad \lVert A \rVert_* = \sum_i \sigma_i
$$

![eckart-young and matrix norms notes](./assets/page-01.png)

---

## vector norms, spd ellipsoids and regularization

unit balls $\lVert v \rVert = 1$ reveal why **$L_2$ regularization (ridge)** shrinks coefficients smoothly along a circle/sphere, while **$L_1$ regularization (lasso)** hits diamond corners on the axes to produce sparse solutions:

$$
\lVert v \rVert_p = \left(\sum_i |v_i|^p\right)^{1/p}, \qquad \lVert v \rVert_S = \sqrt{v^T S v} \;\; (S \succ 0)
$$

$$
\text{ridge } (L_2):\quad \min_x \lVert A x - b \rVert_2^2 + \lambda \lVert x \rVert_2^2 \implies \hat{x} = (A^T A + \lambda I)^{-1} A^T b
$$

$$
\text{lasso } (L_1):\quad \min_x \lVert A x - b \rVert_2^2 + \lambda \lVert x \rVert_1
$$

![unit norm balls and pca projection](./assets/norms_and_pca.png)

![vector norms and regularization notes](./assets/page-02.png)

---

## four ways to solve least squares and pca

comparing normal equations ($A^T A \hat{x} = A^T b$), qr ($R\hat{x} = Q^T b$), svd pseudoinverse ($\hat{x} = V \Sigma^+ U^T b$), and gradient descent — followed by full pca from scratch (mean centering $\tilde{X} = X - \mu$, covariance $C = \frac{1}{n}\tilde{X}^T\tilde{X}$, eigendecomposition, svd equivalence $\lambda_i = \sigma_i^2 / n$, and top $k$ projection $Z = \tilde{X} V_k$).

![least squares methods and pca notes](./assets/page-03.png)

### computational verification

```python
X_raw = np.array([
    [12.0, 6.0],
    [11.0, 7.0],
    [9.0, 3.0],
    [8.0, 4.0]
])
mean, X_c, cov, eigvals, eigvecs, ratios, Z_1d = pca_from_scratch(X_raw, n_components=1)
```

```text
vector norms -> L1=9.00, L2=5.3852, Linf=4.00, L0=3
SPD weighted norm ||[1, 1]||_S = 2.2361
matrix norms -> spectral=4.00, frobenius=5.4772, nuclear=10.00
eckart-young rank-2 error -> ||A - A_2||_2 = 2.0000 (== sigma_3)
4 least squares methods agree: [0.6667 2.    ]
ridge solution (lam=0.5): [0.7805 1.7561] | norm shrunk: True

pca mean: [10.  5.]
covariance matrix:
 [[2.5 2. ]
 [2.  2.5]]
eigenvalues: [4.5 0.5]
explained variance ratios: [0.9 0.1]
1d projections (PC1): [ 2.1213  2.1213 -2.1213 -2.1213]
svd connection (sigma^2 / n == lambda) verified: True
```

---

## real-world and robotics applications

- **3d lidar surface normal estimation**: running pca on local point-cloud neighborhoods extracts the plane normal directly from the eigenvector of the smallest eigenvalue $\lambda_3$.
- **mahalanobis distance in ekf/slam**: the spd weighted norm $\lVert r \rVert_S = \sqrt{r^T S^{-1} r}$ is the exact innovation gating test used in kalman filters and slam to reject outlier measurements.
- **regularized least squares in control & ml**: adding $\lambda I$ (damped least squares / levenberg-marquardt / ridge) keeps near-singular jacobians invertible during inverse kinematics and nonlinear slam optimization.
