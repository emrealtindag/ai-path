import os
import sys
import numpy as np


# ---------------------------------------------------------
# 1. vector & matrix norms + eckart-young theorem (pages 1-2)
# ---------------------------------------------------------
v = np.array([3.0, -4.0, 0.0, 2.0])
l1 = np.sum(np.abs(v))
l2 = np.sqrt(np.sum(v ** 2))
linf = np.max(np.abs(v))
l0 = int(np.sum(v != 0))
print(f"vector norms -> L1={l1:.2f}, L2={l2:.4f}, Linf={linf:.2f}, L0={l0}")
assert np.isclose(l1, np.linalg.norm(v, 1))
assert np.isclose(l2, np.linalg.norm(v, 2))
assert np.isclose(linf, np.linalg.norm(v, np.inf))

# SPD weighted norm ||v||_S = sqrt(v^T S v)
S_spd = np.array([[2.0, 0.0], [0.0, 3.0]])
v2 = np.array([1.0, 1.0])
s_norm = np.sqrt(v2 @ S_spd @ v2)
print(f"SPD weighted norm ||[1, 1]||_S = {s_norm:.4f}")
assert np.isclose(s_norm, np.sqrt(5.0))

# Eckart-Young: closest rank-k matrix to A via truncated SVD
rng = np.random.default_rng(7)
U_r, _ = np.linalg.qr(rng.normal(size=(4, 4)))
V_r, _ = np.linalg.qr(rng.normal(size=(4, 4)))
sigmas = np.array([4.0, 3.0, 2.0, 1.0])
A_ey = U_r @ np.diag(sigmas) @ V_r.T

U_s, s_vals, Vt_s = np.linalg.svd(A_ey)
k = 2
A_k = (U_s[:, :k] * s_vals[:k]) @ Vt_s[:k, :]

spec_norm = s_vals[0]
frob_norm = np.sqrt(np.sum(s_vals ** 2))
nuc_norm = np.sum(s_vals)
assert np.isclose(spec_norm, np.linalg.norm(A_ey, 2))
assert np.isclose(frob_norm, np.linalg.norm(A_ey, "fro"))
assert np.isclose(np.linalg.norm(A_ey - A_k, 2), s_vals[k])
assert np.isclose(np.linalg.norm(A_ey - A_k, "fro"), np.sqrt(np.sum(s_vals[k:] ** 2)))
print(f"matrix norms -> spectral={spec_norm:.2f}, frobenius={frob_norm:.4f}, nuclear={nuc_norm:.2f}")
print(f"eckart-young rank-2 error -> ||A - A_2||_2 = {np.linalg.norm(A_ey - A_k, 2):.4f} (== sigma_3)")


# ---------------------------------------------------------
# 2. four ways to solve least squares + ridge regularization (pages 2-3)
# ---------------------------------------------------------
A_ls = np.array([
    [1.0, 0.0],
    [1.0, 1.0],
    [1.0, 2.0]
])
b_ls = np.array([1.0, 2.0, 5.0])

# (1) normal equations
x_normal = np.linalg.solve(A_ls.T @ A_ls, A_ls.T @ b_ls)

# (2) qr factorization
Q_ls, R_ls = np.linalg.qr(A_ls)
x_qr = np.linalg.solve(R_ls, Q_ls.T @ b_ls)

# (3) svd pseudoinverse A^+ = V Sigma^+ U^T
U_l, s_l, Vt_l = np.linalg.svd(A_ls, full_matrices=False)
x_svd = Vt_l.T @ ((U_l.T @ b_ls) / s_l)

# (4) gradient descent
x_gd = np.zeros(2)
alpha = 0.05
for _ in range(1500):
    x_gd = x_gd - alpha * (A_ls.T @ (A_ls @ x_gd - b_ls))

assert np.allclose(x_normal, x_qr)
assert np.allclose(x_normal, x_svd)
assert np.allclose(x_normal, x_gd, atol=1e-5)
print("4 least squares methods agree:", np.round(x_svd, 4))

# ridge regression (L2 regularization): (A^T A + lam I)^{-1} A^T b
lam = 0.5
x_ridge = np.linalg.solve(A_ls.T @ A_ls + lam * np.eye(2), A_ls.T @ b_ls)
assert np.linalg.norm(x_ridge) < np.linalg.norm(x_normal)
print("ridge solution (lam=0.5):", np.round(x_ridge, 4), "| norm shrunk:", True)


# ---------------------------------------------------------
# 3. principal component analysis (pca) from scratch (page 3)
# ---------------------------------------------------------
def pca_from_scratch(X, n_components=1):
    X = np.array(X, dtype=float)
    mean = X.mean(axis=0)
    X_centered = X - mean
    cov = (X_centered.T @ X_centered) / len(X)

    eigvals, eigvecs = np.linalg.eigh(cov)
    order = np.argsort(eigvals)[::-1]
    eigvals = eigvals[order]
    eigvecs = eigvecs[:, order]

    # deterministic sign convention for readability
    for i in range(eigvecs.shape[1]):
        if eigvecs[0, i] < 0:
            eigvecs[:, i] = -eigvecs[:, i]

    ratios = eigvals / np.sum(eigvals)
    V_k = eigvecs[:, :n_components]
    Z = X_centered @ V_k
    return mean, X_centered, cov, eigvals, eigvecs, ratios, Z


# shifted (non-zero mean) example -> centers to [[2,1],[1,2],[-1,-2],[-2,-1]]
X_raw = np.array([
    [12.0, 6.0],
    [11.0, 7.0],
    [9.0, 3.0],
    [8.0, 4.0]
])
mean, X_c, cov, eigvals, eigvecs, ratios, Z_1d = pca_from_scratch(X_raw, n_components=1)

print("\npca mean:", mean)
print("covariance matrix:\n", cov)
print("eigenvalues:", np.round(eigvals, 4))
print("explained variance ratios:", np.round(ratios, 4))
print("1d projections (PC1):", np.round(Z_1d.ravel(), 4))

assert np.allclose(mean, [10.0, 5.0])
assert np.allclose(cov, [[2.5, 2.0], [2.0, 2.5]])
assert np.allclose(eigvals, [4.5, 0.5])
assert np.allclose(ratios, [0.9, 0.1])
assert np.isclose(Z_1d[0, 0], 3.0 / np.sqrt(2.0))

# verify exact SVD connection: lambda_i = sigma_i^2 / n
_, s_pca, Vt_pca = np.linalg.svd(X_c, full_matrices=False)
assert np.allclose(s_pca ** 2 / len(X_c), eigvals)
print("svd connection (sigma^2 / n == lambda) verified:", True)


# ---------------------------------------------------------
# 4. visualization: unit norm balls + pca projection
# ---------------------------------------------------------
def save_norms_and_pca_plot(output_path):
    import matplotlib.pyplot as plt

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.8))
    fig.patch.set_facecolor("white")

    # panel 1: L1, L2, Linf unit balls + SPD ellipse
    theta = np.linspace(0, 2 * np.pi, 400)
    ax1.plot(np.cos(theta), np.sin(theta), color="#1f77b4", lw=2.0, label="$\\|v\\|_2 = 1$ (L2 circle)")
    l1_x = [1, 0, -1, 0, 1]
    l1_y = [0, 1, 0, -1, 0]
    ax1.plot(l1_x, l1_y, color="#d62728", lw=2.0, label="$\\|v\\|_1 = 1$ (L1 diamond)")
    linf_x = [1, -1, -1, 1, 1]
    linf_y = [1, 1, -1, -1, 1]
    ax1.plot(linf_x, linf_y, color="#2ca02c", lw=1.8, linestyle="--", label="$\\|v\\|_\\infty = 1$ (L$\\infty$ square)")
    ax1.plot(np.cos(theta) / np.sqrt(2.0), np.sin(theta) / np.sqrt(3.0), color="#9467bd", lw=2.0, label="$v^T S v = 1$ (SPD ellipse)")
    ax1.axhline(0, color="#cccccc", lw=0.8)
    ax1.axvline(0, color="#cccccc", lw=0.8)
    ax1.set_xlim(-1.45, 1.45)
    ax1.set_ylim(-1.45, 1.45)
    ax1.set_aspect("equal", "box")
    ax1.grid(True, linestyle="--", alpha=0.35)
    ax1.set_title("unit balls of vector norms ($\\|v\\| = 1$)", fontsize=11)
    ax1.legend(loc="upper right", fontsize=8.5, framealpha=0.92)

    # panel 2: PCA cloud, PC1/PC2 axes, and orthogonal projections
    v1 = eigvecs[:, 0]
    v2 = eigvecs[:, 1]
    t_line = np.linspace(-3.0, 3.0, 50)
    ax2.plot(t_line * v1[0], t_line * v1[1], color="#d62728", lw=1.6, alpha=0.55, label="PC1 axis (90% variance)")
    proj_pts = Z_1d @ v1.reshape(1, -1)
    for orig, proj in zip(X_c, proj_pts):
        ax2.plot([orig[0], proj[0]], [orig[1], proj[1]], color="#888888", linestyle=":", lw=1.3)
    ax2.scatter(X_c[:, 0], X_c[:, 1], color="#1f77b4", s=65, zorder=4, label="centered data $\\tilde{X}$")
    ax2.scatter(proj_pts[:, 0], proj_pts[:, 1], color="#d62728", marker="x", s=70, lw=2.0, zorder=5, label="1D projection $z_1 v_1$")
    ax2.quiver(0, 0, v1[0] * 1.8, v1[1] * 1.8, angles="xy", scale_units="xy", scale=1, color="#d62728", width=0.015, zorder=5)
    ax2.quiver(0, 0, v2[0] * 0.9, v2[1] * 0.9, angles="xy", scale_units="xy", scale=1, color="#2ca02c", width=0.015, zorder=5)
    ax2.text(0.42, 1.25, "$v_1$ (90%)", color="#d62728", fontsize=9.5, fontweight="bold")
    ax2.text(v2[0] * 1.15, v2[1] * 1.15 - 0.15, "$v_2$ (10%)", color="#2ca02c", fontsize=9.5, fontweight="bold")
    ax2.axhline(0, color="#cccccc", lw=0.8)
    ax2.axvline(0, color="#cccccc", lw=0.8)
    ax2.set_xlim(-2.8, 2.8)
    ax2.set_ylim(-2.8, 2.8)
    ax2.set_aspect("equal", "box")
    ax2.grid(True, linestyle="--", alpha=0.35)
    ax2.set_title("pca projection onto principal axis $v_1$", fontsize=11)
    ax2.legend(loc="upper left", fontsize=8.5, framealpha=0.92)

    plt.tight_layout()
    plt.savefig(output_path, dpi=160, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__" and "--save-plot" in sys.argv:
    out = os.path.join(os.path.dirname(__file__), "..", "assets", "norms_and_pca.png")
    save_norms_and_pca_plot(out)
    print("saved norms and pca plot to", out)
