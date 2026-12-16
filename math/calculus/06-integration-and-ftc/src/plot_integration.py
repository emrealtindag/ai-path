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

# Panel 1: Right-endpoint Riemann sum for int_0^2 (2x + 1) dx = 6
x1 = np.linspace(0, 2, 200)
ax1.plot(x1, 2 * x1 + 1, color="#1f77b4", lw=2.3, label=r"$f(x) = 2x + 1$")
n = 8
dx = 2.0 / n
right_x = np.linspace(dx, 2.0, n)
ax1.bar(right_x - dx, 2 * right_x + 1, width=dx, align="edge",
        color="#ff7f0e", alpha=0.35, edgecolor="#d95f02", lw=1.1, label=f"right Riemann (n={n}, sum={np.sum((2*right_x+1)*dx):.2f})")
ax1.set_xlim(-0.1, 2.2)
ax1.set_ylim(0, 5.6)
ax1.set_title(r"Riemann Sum Approximation of $\int_0^2 (2x+1)\,dx = 6$")
ax1.set_xlabel("x")
ax1.set_ylabel("y")
ax1.legend(loc="upper left")

# Panel 2: Signed vs total area for y = -x^2 - 2x on [-3, 2]
x2 = np.linspace(-3, 2, 400)
y2 = -(x2**2) - 2 * x2
ax2.plot(x2, y2, color="#1f77b4", lw=2.2, label=r"$y = -x^2 - 2x$")
ax2.axhline(0, color="black", lw=0.9)
ax2.fill_between(x2, y2, 0, where=(y2 >= 0), color="#2ca02c", alpha=0.35, label="positive area (+4/3)")
ax2.fill_between(x2, y2, 0, where=(y2 < 0), color="#d62728", alpha=0.30, label="negative areas (-4/3, -20/3)")
ax2.set_title("Signed Integral (-20/3) vs Total Area (28/3)")
ax2.set_xlabel("x")
ax2.set_ylabel("y")
ax2.legend(loc="lower left")

plt.tight_layout()
out = ASSETS / "riemann_and_signed_area.png"
plt.savefig(out, bbox_inches="tight")
plt.close()
print("Saved:", out)

# Second figure: Max-Min Inequality bound & FTC area accumulation
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.6), dpi=180)

xb = np.linspace(0, 1, 300)
yb = np.sqrt(1 + np.cos(xb))
ax1.plot(xb, yb, color="#1f77b4", lw=2.3, label=r"$f(x) = \sqrt{1 + \cos x}$")
ax1.fill_between(xb, 0, yb, color="#1f77b4", alpha=0.22, label=r"$\int_0^1 f(x)\,dx \approx 1.356$")
ax1.axhline(np.sqrt(2), color="#d62728", ls="--", lw=1.8, label=r"upper bound $\max f = \sqrt{2} \approx 1.414$")
ax1.fill_between(xb, yb, np.sqrt(2), color="#d62728", alpha=0.08)
ax1.set_ylim(0, 1.65)
ax1.set_title("Max-Min Integral Inequality on [0, 1]")
ax1.set_xlabel("x")
ax1.set_ylabel("y")
ax1.legend(loc="lower left", fontsize=8.5)

xf = np.linspace(0, 2.5, 300)
ax2.plot(xf, np.cos(xf**2) * 2 * xf, color="#9467bd", lw=2.2, label=r"$F'(x) = 2x\cos(x^2)$")
ax2.axhline(0, color="black", lw=0.7)
ax2.set_title(r"FTC Part 1 + Chain Rule: $\frac{d}{dx}\int_1^{x^2} \cos t\,dt$")
ax2.set_xlabel("x")
ax2.set_ylabel("F'(x)")
ax2.legend(loc="upper left")

plt.tight_layout()
out2 = ASSETS / "ftc_and_maxmin_bound.png"
plt.savefig(out2, bbox_inches="tight")
plt.close()
print("Saved:", out2)
