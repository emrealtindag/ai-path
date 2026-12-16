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

fig = plt.figure(figsize=(12.5, 5.0), dpi=180)

# Panel 1: Area between y = 2 - x^2 and y = -x on [-1, 2]
ax1 = fig.add_subplot(1, 2, 1)
x1 = np.linspace(-1.7, 2.5, 400)
y_top = 2 - x1**2
y_bot = -x1
ax1.plot(x1, y_top, color="#1f77b4", lw=2.2, label=r"$y = 2 - x^2$")
ax1.plot(x1, y_bot, color="#d62728", lw=2.2, label=r"$y = -x$")
xf = np.linspace(-1, 2, 300)
ax1.fill_between(xf, -xf, 2 - xf**2, color="#2ca02c", alpha=0.28, label=r"area $A = \int_{-1}^{2}(2-x^2+x)\,dx = 9/2$")
ax1.scatter([-1, 2], [1, -2], color="black", s=45, zorder=5)
ax1.axhline(0, color="black", lw=0.7)
ax1.axvline(0, color="black", lw=0.7)
ax1.set_title("Area Enclosed Between Two Curves")
ax1.set_xlabel("x")
ax1.set_ylabel("y")
ax1.legend(loc="lower left", fontsize=9)

# Panel 2: 3D solid of revolution y = sqrt(x) about x-axis (0 <= x <= 4), V = 8*pi
ax2 = fig.add_subplot(1, 2, 2, projection="3d")
x3 = np.linspace(0, 4, 80)
theta = np.linspace(0, 2 * np.pi, 60)
X, T = np.meshgrid(x3, theta)
R = np.sqrt(X)
Y = R * np.cos(T)
Z = R * np.sin(T)
ax2.plot_surface(X, Y, Z, color="#1f77b4", alpha=0.45, edgecolor="none")

# Highlight a circular cross-section disk at x = 2.25
x_disk = 2.25
r_disk = np.sqrt(x_disk)
ax2.plot(np.full_like(theta, x_disk), r_disk * np.cos(theta), r_disk * np.sin(theta),
         color="#d62728", lw=2.5, label=r"disk $A(x)=\pi R(x)^2$")
ax2.plot(x3, np.sqrt(x3), np.zeros_like(x3), color="#111111", lw=2.2)
ax2.set_title(r"Disk Method: $y=\sqrt{x}$ about x-axis ($V = 8\pi$)")
ax2.set_xlabel("x")
ax2.set_ylabel("y")
ax2.set_zlabel("z")
ax2.view_init(elev=22, azim=-55)
ax2.legend(loc="upper left", fontsize=9)

plt.tight_layout()
out = ASSETS / "areas_and_disk_volumes.png"
plt.savefig(out, bbox_inches="tight")
plt.close()
print("Saved:", out)
