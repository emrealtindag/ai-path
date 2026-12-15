import numpy as np


def verify_trig_identities(angles):
    pythagorean_ok = np.allclose(np.sin(angles) ** 2 + np.cos(angles) ** 2, 1.0)
    double_sin_ok = np.allclose(np.sin(2 * angles), 2 * np.sin(angles) * np.cos(angles))
    double_cos_ok = np.allclose(np.cos(2 * angles), np.cos(angles) ** 2 - np.sin(angles) ** 2)
    half_sin_ok = np.allclose(np.sin(angles) ** 2, (1.0 - np.cos(2 * angles)) / 2.0)
    half_cos_ok = np.allclose(np.cos(angles) ** 2, (1.0 + np.cos(2 * angles)) / 2.0)
    return pythagorean_ok and double_sin_ok and double_cos_ok and half_sin_ok and half_cos_ok


def verify_special_inequalities(angles):
    sin_bound = np.all(np.abs(np.sin(angles)) <= np.abs(angles) + 1e-12)
    cos_bound = np.all(np.abs(1.0 - np.cos(angles)) <= np.abs(angles) + 1e-12)
    return bool(sin_bound and cos_bound)


def approximate_euler_e(x_values):
    return [(x, (1.0 + 1.0 / x) ** x) for x in x_values]


def main():
    # 1. trigonometric identities
    angles = np.linspace(-2.0 * np.pi, 2.0 * np.pi, 500)
    print("trig identities hold on [-2pi, 2pi]:", verify_trig_identities(angles))

    # 2. exact addition formula example: sin(7pi/12) = (sqrt(2) + sqrt(6)) / 4
    exact_val = (np.sqrt(2.0) + np.sqrt(6.0)) / 4.0
    computed_val = np.sin(7.0 * np.pi / 12.0)
    print(f"sin(7pi/12) computed={computed_val:.10f}, exact={exact_val:.10f}, match={np.isclose(computed_val, exact_val)}")

    # 3. two special trig inequalities
    print("special inequalities |sin(t)|<=|t| and |1-cos(t)|<=|t|:", verify_special_inequalities(angles))

    # 4. convergence of (1 + 1/x)^x -> e
    print("approximations of e via (1 + 1/x)^x:")
    for x, val in approximate_euler_e([10, 100, 1000, 10000, 1000000]):
        print(f"  x={x:<8d} -> {val:.10f} (err={abs(val - np.e):.2e})")

    # 5. inverse trigonometric principal values
    print(f"arcsin(sqrt(3)/2) = {np.arcsin(np.sqrt(3.0)/2.0):.6f} (pi/3 = {np.pi/3.0:.6f})")
    print(f"arccos(-1/2)      = {np.arccos(-0.5):.6f} (2pi/3 = {2.0*np.pi/3.0:.6f})")


if __name__ == "__main__":
    main()
