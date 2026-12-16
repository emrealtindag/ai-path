from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

ASSETS = Path(__file__).resolve().parents[1] / "assets"
ASSETS.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "figure.facecolor": "white",
    "axes.facecolor": "#fafafa",
    "axes.grid": True,
    "grid.alpha": 0.3,
    "font.size": 10,
})

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.8), dpi=180)

# Panel 1: Special trigonometric inequality -|theta| <= sin(theta) <= |theta|
t = np.linspace(-2.5, 2.5, 400)
ax1.plot(t, np.sin(t), color="#1f77b4", lw=2.2, label=r"$y = \sin\theta$")
ax1.plot(t, np.abs(t), color="#d62728", ls="--", lw=1.6, label=r"$y = |\theta|$")
ax1.plot(t, -np.abs(t), color="#d62728", ls="--", lw=1.6, label=r"$y = -|\theta|$")
ax1.fill_between(t, -np.abs(t), np.abs(t), color="#d62728", alpha=0.07)
ax1.axhline(0, color="black", lw=0.8)
ax1.axvline(0, color="black", lw=0.8)
ax1.set_ylim(-2.6, 2.6)
ax1.set_title(r"Special Trig Inequality: $-|\theta| \leq \sin\theta \leq |\theta|$")
ax1.set_xlabel(r"$\theta$ (radians)")
ax1.set_ylabel("value")
ax1.legend(loc="upper right", frameon=True)

# Panel 2: Convergence of (1 + 1/x)^x -> e
xs = np.linspace(0.5, 40, 400)
ys = (1.0 + 1.0 / xs) ** xs
ax2.plot(xs, ys, color="#2ca02c", lw=2.2, label=r"$f(x) = (1 + 1/x)^x$")
ax2.axhline(np.e, color="#ff7f0e", ls="--", lw=1.8, label=rf"$y = e \approx {np.e:.4f}$")
ax2.set_ylim(1.5, 2.95)
ax2.set_title(r"Natural Exponential Limit: $\lim_{x \to \infty}(1 + 1/x)^x = e$")
ax2.set_xlabel("x")
ax2.set_ylabel("f(x)")
ax2.legend(loc="lower right", frameon=True)

plt.tight_layout()
out = ASSETS / "trig_and_euler_limit.png"
plt.savefig(out, bbox_inches="tight")
plt.close()
print("Saved:", out)
