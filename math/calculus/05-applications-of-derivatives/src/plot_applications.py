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
    "font.size": 9.5,
})

fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(15, 4.6), dpi=180)

# Panel 1: f(x) = (x + 1)^2 / (1 + x^2)
x1 = np.linspace(-6, 6, 500)
y1 = (x1 + 1) ** 2 / (1 + x1**2)
ax1.plot(x1, y1, color="#1f77b4", lw=2.2, label=r"$f(x) = \frac{(x+1)^2}{1+x^2}$")
ax1.axhline(1, color="#ff7f0e", ls="--", lw=1.4, label="HA: y = 1")
ax1.scatter([-1, 1], [0, 2], color="#d62728", s=50, zorder=5, label="extrema (-1,0), (1,2)")
inf_x = np.array([-np.sqrt(3), 0, np.sqrt(3)])
inf_y = (inf_x + 1) ** 2 / (1 + inf_x**2)
ax1.scatter(inf_x, inf_y, color="#2ca02c", marker="D", s=40, zorder=5, label="inflection pts")
ax1.set_ylim(-0.3, 2.4)
ax1.set_title(r"Ex 8: $f(x) = (x+1)^2 / (1+x^2)$")
ax1.legend(loc="lower right", fontsize=8)

# Panel 2: f(x) = (x^2 + 4) / (2x)
x2l = np.linspace(-7, -0.35, 300)
x2r = np.linspace(0.35, 7, 300)
ax2.plot(x2l, (x2l**2 + 4) / (2 * x2l), color="#1f77b4", lw=2.2, label=r"$f(x) = \frac{x^2+4}{2x}$")
ax2.plot(x2r, (x2r**2 + 4) / (2 * x2r), color="#1f77b4", lw=2.2)
x_ob = np.linspace(-7, 7, 200)
ax2.plot(x_ob, x_ob / 2, color="#ff7f0e", ls="--", lw=1.4, label="oblique: y = x/2")
ax2.axvline(0, color="#d62728", ls=":", lw=1.3, label="VA: x = 0")
ax2.scatter([-2, 2], [-2, 2], color="#d62728", s=50, zorder=5)
ax2.set_ylim(-7, 7)
ax2.set_title(r"Ex 9: $f(x) = (x^2+4)/(2x)$")
ax2.legend(loc="upper left", fontsize=8)

# Panel 3: f(x) = e^(2/x)
x3l = np.linspace(-6, -0.05, 300)
x3r = np.linspace(0.85, 6, 300)
ax3.plot(x3l, np.exp(2 / x3l), color="#1f77b4", lw=2.2, label=r"$f(x) = e^{2/x}$")
ax3.plot(x3r, np.exp(2 / x3r), color="#1f77b4", lw=2.2)
ax3.axhline(1, color="#ff7f0e", ls="--", lw=1.4, label="HA: y = 1")
ax3.axvline(0, color="#d62728", ls=":", lw=1.3, label="VA: x = 0+")
ax3.scatter([-1], [np.exp(-2)], color="#2ca02c", marker="D", s=45, zorder=5, label=r"inflection $(-1, e^{-2})$")
ax3.set_ylim(-0.3, 8)
ax3.set_title(r"Ex 10: $f(x) = e^{2/x}$")
ax3.legend(loc="upper right", fontsize=8)

plt.tight_layout()
out = ASSETS / "curve_sketching_gallery.png"
plt.savefig(out, bbox_inches="tight")
plt.close()
print("Saved:", out)
