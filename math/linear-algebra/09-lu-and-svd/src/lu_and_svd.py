import os
import sys
import numpy as np
from scipy.linalg import lu as scipy_lu


# ---------------------------------------------------------
# 1. lu decomposition from scratch (doolittle, page 1)
#    A = L @ U where L is unit lower triangular and U is upper triangular
# ---------------------------------------------------------
def lu_decomposition(A):
    A = np.array(A, dtype=float)
    n, m = A.shape
    if n != m:
        raise ValueError("lu decomposition requires a square matrix")

    L = np.eye(n, dtype=float)
    U = A.copy()

    for k in range(n - 1):
        if np.isclose(U[k, k], 0.0):
            raise ValueError("zero pivot encountered; partial pivoting (PA = LU) is required")
        for i in range(k + 1, n):
            multiplier = U[i, k] / U[k, k]
            L[i, k] = multiplier
            U[i, k:] = U[i, k:] - multiplier * U[k, k:]

    return L, U


def plu_decomposition(A):
    """LU decomposition with partial pivoting: P @ A = L @ U."""
    A = np.array(A, dtype=float)
    n, m = A.shape
    if n != m:
        raise ValueError("plu decomposition requires a square matrix")

    P = np.eye(n, dtype=float)
    L = np.eye(n, dtype=float)
    U = A.copy()

    for k in range(n - 1):
        pivot_row = k + int(np.argmax(np.abs(U[k:, k])))
        if np.isclose(U[pivot_row, k], 0.0):
            continue
        if pivot_row != k:
            U[[k, pivot_row]] = U[[pivot_row, k]]
            P[[k, pivot_row]] = P[[pivot_row, k]]
            if k > 0:
                L[[k, pivot_row], :k] = L[[pivot_row, k], :k]
        for i in range(k + 1, n):
            multiplier = U[i, k] / U[k, k]
            L[i, k] = multiplier
            U[i, k:] = U[i, k:] - multiplier * U[k, k:]

    return P, L, U


def lu_solve(L, U, b):
    """Solve L @ U @ x = b via forward then back substitution."""
    n = len(b)
    y = np.zeros(n, dtype=float)
    for i in range(n):
        y[i] = b[i] - np.dot(L[i, :i], y[:i])

    x = np.zeros(n, dtype=float)
    for i in range(n - 1, -1, -1):
        x[i] = (y[i] - np.dot(U[i, i + 1:], x[i + 1:])) / U[i, i]
    return x


# page 1 worked example: A = [[2, 4], [6, 13]]
A_lu = np.array([
    [2.0, 4.0],
    [6.0, 13.0]
])
L, U = lu_decomposition(A_lu)
print("L:\n", L)
print("U:\n", U)
print("L @ U == A:", np.allclose(L @ U, A_lu))
print("L @ U == U @ L:", np.allclose(L @ U, U @ L))
assert np.allclose(L @ U, A_lu)
assert not np.allclose(L @ U, U @ L)

# solving A x = b using L and U
b_lu = np.array([10.0, 31.0])
x_lu = lu_solve(L, U, b_lu)
print("solution x for A x = [10, 31]:", np.round(x_lu, 4))
assert np.allclose(A_lu @ x_lu, b_lu)

# zero-pivot matrix requiring partial pivoting (P A = L U)
A_piv = np.array([
    [0.0, 2.0, 1.0],
    [1.0, -2.0, -3.0],
    [-1.0, 1.0, 2.0]
])
P, Lp, Up = plu_decomposition(A_piv)
print("PA == LU (partial pivoting):", np.allclose(P @ A_piv, Lp @ Up))
assert np.allclose(P @ A_piv, Lp @ Up)
P_sp, L_sp, U_sp = scipy_lu(A_piv)
assert np.allclose(P_sp @ L_sp @ U_sp, A_piv)


# ---------------------------------------------------------
# 2. singular value decomposition (svd) from scratch (page 2)
#    A = U @ Sigma @ V^T
# ---------------------------------------------------------
def svd_from_scratch(A, tol=1e-10):
    A = np.array(A, dtype=float)
    m, n = A.shape

    # right singular vectors and singular values from A^T A
    eigvals, V = np.linalg.eigh(A.T @ A)
    order = np.argsort(eigvals)[::-1]
    eigvals = np.maximum(eigvals[order], 0.0)
    V = V[:, order]
    sigmas = np.sqrt(eigvals)

    # left singular vectors u_i = (1 / sigma_i) * A v_i for nonzero singular values
    u_cols = []
    for i, s in enumerate(sigmas):
        if s > tol and len(u_cols) < m:
            u_cols.append((A @ V[:, i]) / s)

    # complete U to an m x m orthonormal basis via gram-schmidt on standard basis
    for k in range(m):
        if len(u_cols) == m:
            break
        e = np.zeros(m, dtype=float)
        e[k] = 1.0
        for u in u_cols:
            e = e - np.dot(e, u) * u
        norm = np.linalg.norm(e)
        if norm > tol:
            u_cols.append(e / norm)

    U_mat = np.column_stack(u_cols)
    Sigma = np.zeros((m, n), dtype=float)
    for i in range(min(m, n)):
        Sigma[i, i] = sigmas[i]

    return U_mat, Sigma, V.T


# page 2 worked example: A = [[3, 0], [4, 0]]
A_svd = np.array([
    [3.0, 0.0],
    [4.0, 0.0]
])
U_s, Sigma_s, Vt_s = svd_from_scratch(A_svd)
print("\nU (page 2 example):\n", np.round(U_s, 4))
print("Sigma (page 2 example):\n", np.round(Sigma_s, 4))
print("V^T (page 2 example):\n", np.round(Vt_s, 4))
print("U @ Sigma @ V^T == A:", np.allclose(U_s @ Sigma_s @ Vt_s, A_svd))
print("U orthogonal:", np.allclose(U_s.T @ U_s, np.eye(2)))
print("V^T orthogonal:", np.allclose(Vt_s @ Vt_s.T, np.eye(2)))
assert np.allclose(U_s @ Sigma_s @ Vt_s, A_svd)
assert np.allclose(U_s.T @ U_s, np.eye(2))
assert np.allclose(Vt_s @ Vt_s.T, np.eye(2))

# rank-1 outer product expansion: A = sum_i sigma_i u_i v_i^T
A_outer = sum(
    Sigma_s[i, i] * np.outer(U_s[:, i], Vt_s[i, :])
    for i in range(min(A_svd.shape))
)
print("outer-product sum == A:", np.allclose(A_outer, A_svd))
assert np.allclose(A_outer, A_svd)

# rectangular matrix check (3x2) and full-rank 2x2 check
A_rect = np.array([
    [1.0, 2.0],
    [3.0, 4.0],
    [5.0, 6.0]
])
Ur, Sr, Vtr = svd_from_scratch(A_rect)
assert np.allclose(Ur @ Sr @ Vtr, A_rect)
assert np.allclose(Ur.T @ Ur, np.eye(3))
assert np.allclose(Vtr @ Vtr.T, np.eye(2))
print("3x2 rectangular svd verified:", np.allclose(Ur @ Sr @ Vtr, A_rect))


# ---------------------------------------------------------
# 3. geometric visualization of svd: rotate -> stretch -> rotate
# ---------------------------------------------------------
def save_svd_geometry_plot(output_path):
    import matplotlib.pyplot as plt

    A_vis = np.array([
        [2.2, 0.9],
        [0.6, 1.4]
    ])
    Uv, Sv, Vtv = np.linalg.svd(A_vis)
    if Vtv[0, 0] < 0:
        Vtv[0] = -Vtv[0]
        Uv[:, 0] = -Uv[:, 0]
    if Vtv[1, 1] < 0:
        Vtv[1] = -Vtv[1]
        Uv[:, 1] = -Uv[:, 1]
    Sigma_v = np.diag(Sv)

    theta = np.linspace(0, 2 * np.pi, 300)
    circle = np.vstack([np.cos(theta), np.sin(theta)])
    v1, v2 = Vtv[0], Vtv[1]

    stages = [
        ("1. unit circle ($x$)", circle, v1, v2, ("$v_1$", "$v_2$")),
        ("2. rotate ($V^T x$)", Vtv @ circle, Vtv @ v1, Vtv @ v2, ("$e_1$", "$e_2$")),
        ("3. stretch ($\\Sigma V^T x$)", Sigma_v @ Vtv @ circle, Sigma_v @ Vtv @ v1, Sigma_v @ Vtv @ v2, ("$\\sigma_1 e_1$", "$\\sigma_2 e_2$")),
        ("4. rotate again ($U \\Sigma V^T x = A x$)", Uv @ Sigma_v @ Vtv @ circle, Uv @ Sigma_v @ Vtv @ v1, Uv @ Sigma_v @ Vtv @ v2, ("$\\sigma_1 u_1$", "$\\sigma_2 u_2$")),
    ]

    fig, axes = plt.subplots(1, 4, figsize=(15, 3.8))
    fig.patch.set_facecolor("white")

    for ax, (title, pts, vec1, vec2, labels) in zip(axes, stages):
        ax.axhline(0, color="#cccccc", lw=0.9, zorder=1)
        ax.axvline(0, color="#cccccc", lw=0.9, zorder=1)
        ax.plot(pts[0], pts[1], color="#1f77b4", lw=2.0, zorder=2)
        ax.fill(pts[0], pts[1], color="#1f77b4", alpha=0.08, zorder=1)
        ax.quiver(0, 0, vec1[0], vec1[1], angles="xy", scale_units="xy", scale=1, color="#d62728", width=0.015, zorder=3)
        ax.quiver(0, 0, vec2[0], vec2[1], angles="xy", scale_units="xy", scale=1, color="#2ca02c", width=0.015, zorder=3)
        p1 = vec1 + 0.42 * (vec1 / np.linalg.norm(vec1))
        p2 = vec2 + 0.42 * (vec2 / np.linalg.norm(vec2))
        ax.text(p1[0], p1[1], labels[0], color="#d62728", fontsize=10, fontweight="bold", ha="center", va="center")
        ax.text(p2[0], p2[1], labels[1], color="#2ca02c", fontsize=10, fontweight="bold", ha="center", va="center")
        ax.set_xlim(-3.4, 3.4)
        ax.set_ylim(-3.4, 3.4)
        ax.set_aspect("equal", "box")
        ax.grid(True, linestyle="--", alpha=0.35)
        ax.set_title(title, fontsize=10.5, pad=8)

    fig.suptitle("geometric action of singular value decomposition ($A = U \\Sigma V^T$)", fontsize=12, y=1.02)
    plt.tight_layout()
    plt.savefig(output_path, dpi=160, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__" and "--save-plot" in sys.argv:
    out = os.path.join(os.path.dirname(__file__), "..", "assets", "svd_geometry.png")
    save_svd_geometry_plot(out)
    print("saved svd geometry plot to", out)
