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

# Panel 1: Implicit differentiation circle x^2 + y^2 = 25 and tangent at (3, -4)
theta = np.linspace(0, 2 * np.pi, 400)
ax1.plot(5 * np.cos(theta), 5 * np.sin(theta), color="#1f77b4", lw=2.2, label=r"$x^2 + y^2 = 25$")
xt = np.linspace(-1, 6.5, 100)
yt = -4 + 0.75 * (xt - 3)
ax1.plot(xt, yt, color="#d62728", ls="--", lw=2.0, label=r"tangent at $(3,-4)$, $y' = 3/4$")
ax1.scatter([3], [-4], color="#d62728", s=60, zorder=5)
ax1.annotate("(3, -4)", xy=(3, -4), xytext=(3.4, -5.2), color="#d62728", fontsize=9)
ax1.axhline(0, color="black", lw=0.7)
ax1.axvline(0, color="black", lw=0.7)
ax1.set_aspect("equal", "box")
ax1.set_xlim(-6.5, 6.5)
ax1.set_ylim(-6.5, 6.5)
ax1.set_title("Implicit Differentiation on Circle")
ax1.set_xlabel("x")
ax1.set_ylabel("y")
ax1.legend(loc="upper left")

# Panel 2: Logarithmic differentiation y = x^x and y' = x^x (ln x + 1)
x2 = np.linspace(0.02, 2.2, 400)
y2 = x2**x2
dy2 = y2 * (np.log(x2) + 1.0)
x_min = 1.0 / np.e
y_min = x_min**x_min
ax2.plot(x2, y2, color="#2ca02c", lw=2.2, label=r"$y = x^x$")
ax2.plot(x2, dy2, color="#9467bd", ls="--", lw=1.9, label=r"$y' = x^x(\ln x + 1)$")
ax2.axhline(0, color="black", lw=0.8)
ax2.scatter([x_min], [y_min], color="#d62728", s=55, zorder=5)
ax2.annotate(r"min at $(1/e,\, e^{-1/e})$", xy=(x_min, y_min), xytext=(0.48, 2.2),
             arrowprops=dict(arrowstyle="->", color="#d62728"), fontsize=9, color="#d62728")
ax2.set_ylim(-2.5, 6.5)
ax2.set_title(r"Logarithmic Differentiation: $y = x^x$")
ax2.set_xlabel("x")
ax2.set_ylabel("value")
ax2.legend(loc="upper left")

plt.tight_layout()
out = ASSETS / "implicit_and_log_diff.png"
plt.savefig(out, bbox_inches="tight")
plt.close()
print("Saved:", out)
