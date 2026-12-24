import os
import sys
import numpy as np


# ---------------------------------------------------------
# 1. four equivalent tests for symmetric positive definite matrices
#    A = A^T is positive definite iff x^T A x > 0 for all x != 0
# ---------------------------------------------------------
def is_symmetric(A, tol=1e-10):
    return A.shape[0] == A.shape[1] and np.allclose(A, A.T, atol=tol)


def elimination_pivots(A):
    """Gaussian elimination without row swaps to extract pivots."""
    U = np.array(A, dtype=float).copy()
    n = U.shape[0]
    pivots = []
    for k in range(n):
        piv = U[k, k]
        pivots.append(piv)
        if np.isclose(piv, 0.0):
            return np.array(pivots)
        for i in range(k + 1, n):
            m = U[i, k] / piv
            U[i, k:] -= m * U[k, k:]
    return np.array(pivots)


def leading_principal_minors(A):
    """Sylvester's criterion: determinants of top-left k x k submatrices."""
    n = A.shape[0]
    return np.array([np.linalg.det(A[:k, :k]) for k in range(1, n + 1)])


def cholesky_from_scratch(A):
    """Compute lower triangular L with positive diagonal such that A = L @ L^T."""
    A = np.array(A, dtype=float)
    if not is_symmetric(A):
        raise ValueError("matrix must be symmetric")
    n = A.shape[0]
    L = np.zeros((n, n), dtype=float)
    for i in range(n):
        for j in range(i + 1):
            s = np.dot(L[i, :j], L[j, :j])
            if i == j:
                val = A[i, i] - s
                if val <= 0.0:
                    raise ValueError("matrix is not positive definite")
                L[i, j] = np.sqrt(val)
            else:
                L[i, j] = (A[i, j] - s) / L[j, j]
    return L


# worked example from notes: A = [[2, -1], [-1, 2]]
A = np.array([
    [2.0, -1.0],
    [-1.0, 2.0]
])

eigvals = np.linalg.eigvalsh(A)
pivots = elimination_pivots(A)
minors = leading_principal_minors(A)
L = cholesky_from_scratch(A)

print("symmetric:", is_symmetric(A))
print("1. eigenvalues:", np.round(eigvals, 4), "| all > 0:", bool(np.all(eigvals > 0)))
print("2. pivots:", np.round(pivots, 4), "| all > 0:", bool(np.all(pivots > 0)))
print("3. leading minors:", np.round(minors, 4), "| all > 0:", bool(np.all(minors > 0)))
print("4. cholesky L:\n", np.round(L, 4))
print("   L @ L^T == A:", np.allclose(L @ L.T, A))

assert is_symmetric(A)
assert np.all(eigvals > 0)
assert np.all(pivots > 0)
assert np.all(minors > 0)
assert np.allclose(L @ L.T, A)

# quadratic form check: x^T A x = (x1 - x2)^2 + x1^2 + x2^2 > 0
rng = np.random.default_rng(42)
samples = rng.normal(size=(500, 2))
q_vals = np.einsum("ij,jk,ik->i", samples, A, samples)
print("quadratic form min over 500 nonzero samples:", round(float(q_vals.min()), 6))
assert np.all(q_vals > 0)

# positive semidefinite vs indefinite comparison
A_psd = np.array([[1.0, -1.0], [-1.0, 1.0]])
A_indef = np.array([[1.0, 2.0], [2.0, 1.0]])
print("psd eigenvalues:", np.round(np.linalg.eigvalsh(A_psd), 4))
print("indefinite eigenvalues:", np.round(np.linalg.eigvalsh(A_indef), 4))
assert np.all(np.linalg.eigvalsh(A_psd) >= -1e-12)
assert np.linalg.eigvalsh(A_indef).min() < 0


# ---------------------------------------------------------
# 2. geometric visualization: positive definite bowl vs saddle
# ---------------------------------------------------------
def save_quadratic_form_plot(output_path):
    import matplotlib.pyplot as plt

    grid = np.linspace(-2.0, 2.0, 120)
    X, Y = np.meshgrid(grid, grid)

    Z_pd = A[0, 0] * X**2 + 2 * A[0, 1] * X * Y + A[1, 1] * Y**2
    Z_indef = A_indef[0, 0] * X**2 + 2 * A_indef[0, 1] * X * Y + A_indef[1, 1] * Y**2

    fig = plt.figure(figsize=(11.5, 4.6))
    fig.patch.set_facecolor("white")

    ax1 = fig.add_subplot(1, 2, 1, projection="3d")
    ax1.plot_surface(X, Y, Z_pd, cmap="viridis", alpha=0.88, edgecolor="none")
    ax1.contour(X, Y, Z_pd, zdir="z", offset=0, cmap="viridis", levels=8)
    ax1.set_title("positive definite ($x^T A x > 0$)\nconvex bowl with unique minimum at $0$", fontsize=10.5)
    ax1.set_xlabel("$x_1$")
    ax1.set_ylabel("$x_2$")
    ax1.set_zlabel("$x^T A x$")
    ax1.view_init(elev=26, azim=-55)

    ax2 = fig.add_subplot(1, 2, 2, projection="3d")
    ax2.plot_surface(X, Y, Z_indef, cmap="coolwarm", alpha=0.88, edgecolor="none")
    ax2.set_title("indefinite ($\\lambda_1 > 0, \\lambda_2 < 0$)\nsaddle surface (no minimum)", fontsize=10.5)
    ax2.set_xlabel("$x_1$")
    ax2.set_ylabel("$x_2$")
    ax2.set_zlabel("$x^T A x$")
    ax2.view_init(elev=26, azim=-55)

    plt.tight_layout()
    plt.savefig(output_path, dpi=160, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__" and "--save-plot" in sys.argv:
    out = os.path.join(os.path.dirname(__file__), "..", "assets", "positive_definite_surface.png")
    save_quadratic_form_plot(out)
    print("saved quadratic form plot to", out)
