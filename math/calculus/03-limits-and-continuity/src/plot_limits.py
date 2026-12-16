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

# Panel 1: IVT root existence for f(x) = x^3 - x - 1 on [1, 2]
x1 = np.linspace(0.7, 2.2, 300)
y1 = x1**3 - x1 - 1
root = 1.32471796
ax1.plot(x1, y1, color="#1f77b4", lw=2.2, label=r"$f(x) = x^3 - x - 1$")
ax1.axhline(0, color="black", lw=0.9)
ax1.scatter([1, 2, root], [-1, 5, 0], color=["#d62728", "#2ca02c", "#9467bd"], zorder=5, s=55)
ax1.annotate("f(1) = -1 < 0", xy=(1, -1), xytext=(1.08, -1.7), fontsize=9, color="#d62728")
ax1.annotate("f(2) = 5 > 0", xy=(2, 5), xytext=(1.52, 4.8), fontsize=9, color="#2ca02c")
ax1.annotate(r"root $c \approx 1.3247$", xy=(root, 0), xytext=(0.82, 1.55),
             arrowprops=dict(arrowstyle="->", color="#9467bd"), fontsize=9, color="#9467bd")
ax1.set_title("Intermediate Value Theorem (IVT) on [1, 2]")
ax1.set_xlabel("x")
ax1.set_ylabel("f(x)")
ax1.legend(loc="upper left")

# Panel 2: Vertical and horizontal asymptotes of y = (x + 3) / (x + 2)
xl = np.linspace(-7, -2.12, 300)
xr = np.linspace(-1.88, 3, 300)
ax2.plot(xl, (xl + 3) / (xl + 2), color="#1f77b4", lw=2.2, label=r"$y = \frac{x + 3}{x + 2}$")
ax2.plot(xr, (xr + 3) / (xr + 2), color="#1f77b4", lw=2.2)
ax2.axvline(-2, color="#d62728", ls="--", lw=1.6, label="VA: x = -2")
ax2.axhline(1, color="#ff7f0e", ls="--", lw=1.6, label="HA: y = 1")
ax2.set_ylim(-6, 8)
ax2.set_xlim(-7, 3)
ax2.set_title(r"Vertical & Horizontal Asymptotes of $y = \frac{x+3}{x+2}$")
ax2.set_xlabel("x")
ax2.set_ylabel("y")
ax2.legend(loc="upper left")

plt.tight_layout()
out = ASSETS / "ivt_and_asymptotes.png"
plt.savefig(out, bbox_inches="tight")
plt.close()
print("Saved:", out)
