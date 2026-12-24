# lu decomposition and singular value decomposition (svd)

handwritten notes, mathematical derivations, geometric intuition and from-scratch numerical verifications for lu factorization ($A = L U$ / $P A = L U$) and singular value decomposition ($A = U \Sigma V^T$)

[download full notes pdf](./lu-and-svd.pdf) | [runnable script: src/lu_and_svd.py](./src/lu_and_svd.py)

---

## lu decomposition ($A = L U$)

factoring a square matrix $A \in \mathbb{R}^{n \times n}$ into a unit lower triangular matrix $L$ (storing the gaussian elimination row multipliers $m_{ij}$ below a unit diagonal of $1$s) and an upper triangular matrix $U$ (the row-reduced result of elimination). when a zero pivot appears, row swaps give the general partial-pivoting form $P A = L U$. note that matrix multiplication does not commute, so $L U \neq U L$ in general.

$$
A = L U, \qquad
L = \begin{bmatrix} 1 & 0 & 0 \\ m_{21} & 1 & 0 \\ m_{31} & m_{32} & 1 \end{bmatrix}, \qquad
U = \begin{bmatrix} u_{11} & u_{12} & u_{13} \\ 0 & u_{22} & u_{23} \\ 0 & 0 & u_{33} \end{bmatrix}
$$

once $A = L U$ is computed, solving $A x = b$ splits into two triangular solves: forward substitution $L y = b$, followed by back substitution $U x = y$.

![lu decomposition notes](./assets/page-01.png)

### computational verification

```python
A_lu = np.array([
    [2.0, 4.0],
    [6.0, 13.0]
])
L, U = lu_decomposition(A_lu)
print("L:\n", L)
print("U:\n", U)
print("L @ U == A:", np.allclose(L @ U, A_lu))
print("L @ U == U @ L:", np.allclose(L @ U, U @ L))

x_lu = lu_solve(L, U, np.array([10.0, 31.0]))
print("solution x for A x = [10, 31]:", np.round(x_lu, 4))
```

```text
L:
 [[1. 0.]
 [3. 1.]]
U:
 [[2. 4.]
 [0. 1.]]
L @ U == A: True
L @ U == U @ L: False
solution x for A x = [10, 31]: [3. 1.]
PA == LU (partial pivoting): True
```

---

## singular value decomposition ($A = U \Sigma V^T$)

every matrix $A \in \mathbb{R}^{m \times n}$ — square or rectangular, full-rank or rank-deficient — factors into three matrices representing **rotate** ($V^T$), **stretch along orthogonal axes** ($\Sigma$), and **rotate again** ($U$):

$$
A = U \Sigma V^T = \sum_{i=1}^{r} \sigma_i u_i v_i^T
$$

| factor | shape | property | geometric role |
| :--- | :--- | :--- | :--- |
| $U$ | $m \times m$ | orthogonal ($U^T U = I_m$), columns $u_i = \frac{1}{\sigma_i} A v_i$ | output rotation |
| $\Sigma$ | $m \times n$ | diagonal with $\sigma_1 \ge \sigma_2 \ge \dots \ge 0$, $\sigma_i = \sqrt{\lambda_i(A^T A)}$ | axis scaling |
| $V^T$ | $n \times n$ | orthogonal ($V^T V = I_n$), rows are eigenvectors of $A^T A$ | input rotation |

![geometric action of svd](./assets/svd_geometry.png)

![singular value decomposition notes](./assets/page-02.png)

### computational verification

for the rank-1 example $A = \begin{bmatrix} 3 & 0 \\ 4 & 0 \end{bmatrix}$, $A^T A = \begin{bmatrix} 25 & 0 \\ 0 & 0 \end{bmatrix}$ has eigenvalues $\lambda_1 = 25, \lambda_2 = 0$, giving singular values $\sigma_1 = 5$ and $\sigma_2 = 0$:

```python
A_svd = np.array([
    [3.0, 0.0],
    [4.0, 0.0]
])
U_s, Sigma_s, Vt_s = svd_from_scratch(A_svd)
print("U:\n", np.round(U_s, 4))
print("Sigma:\n", np.round(Sigma_s, 4))
print("V^T:\n", np.round(Vt_s, 4))
print("U @ Sigma @ V^T == A:", np.allclose(U_s @ Sigma_s @ Vt_s, A_svd))
print("outer-product sum == A:", np.allclose(A_outer, A_svd))
```

```text
U (page 2 example):
 [[ 0.6  0.8]
 [ 0.8 -0.6]]
Sigma (page 2 example):
 [[5. 0.]
 [0. 0.]]
V^T (page 2 example):
 [[1. 0.]
 [0. 1.]]
U @ Sigma @ V^T == A: True
U orthogonal: True
V^T orthogonal: True
outer-product sum == A: True
3x2 rectangular svd verified: True
```

---

## real-world and robotics applications

where lu decomposition and svd run directly inside perception, state estimation, and autonomous flight stacks:

- **point cloud registration (icp / kabsch algorithm)**: aligning two 3d lidar or depth-camera point clouds computes the optimal rigid rotation $R \in SO(3)$ via svd of the cross-covariance matrix $H = U \Sigma V^T$, setting $R = V \operatorname{diag}(1, 1, \det(V U^T)) U^T$.
- **two-view 3d vision (essential & fundamental matrix)**: the eight-point algorithm solves a homogeneous linear system $A f = 0$ by taking the last right singular vector of $A$, then enforces the rank-2 constraint by zeroing out the smallest singular value $\sigma_3$ via svd.
- **re-orthogonalizing drone rotation matrices**: projecting a drifted $3 \times 3$ attitude matrix $R$ back onto $SO(3)$ in the nearest frobenius sense reduces to $R_{\text{clean}} = U V^T$ from its svd.
- **fast repeated linear solves in control and ekf**: factoring a fixed system matrix once with $P A = L U$ lets real-time loops solve $A x = b_k$ for many right-hand sides in $O(n^2)$ instead of $O(n^3)$.
