import importlib.util
from pathlib import Path
import unittest

import numpy as np
import sympy as sp

CALC_ROOT = Path(__file__).resolve().parents[1]


def load_module(rel_path, name):
    spec = importlib.util.spec_from_file_location(name, CALC_ROOT / rel_path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class TestCalculusModules(unittest.TestCase):
    def test_functions_and_transcendentals(self):
        mod = load_module(
            "02-functions-and-transcendentals/src/functions_and_transcendentals.py",
            "fn_trans",
        )
        angles = np.linspace(-2.0 * np.pi, 2.0 * np.pi, 200)
        self.assertTrue(mod.verify_trig_identities(angles))
        self.assertTrue(mod.verify_special_inequalities(angles))
        _, approx_e = mod.approximate_euler_e([1000000])[0]
        self.assertAlmostEqual(approx_e, np.e, places=5)

    def test_limits_and_ivt(self):
        mod = load_module("03-limits-and-continuity/src/limits_and_continuity.py", "lim_cont")
        for label, val, expected, ok in mod.verify_limits():
            self.assertTrue(ok, f"Limit failed for {label}: got {val}, expected {expected}")
        root = mod.bisection_root(lambda v: v**3 - v - 1.0, 1.0, 2.0)
        self.assertAlmostEqual(root**3 - root - 1.0, 0.0, places=8)

    def test_differentiation_central_diff(self):
        mod = load_module("04-differentiation-rules/src/differentiation_rules.py", "diff_rules")
        slope = mod.central_diff(lambda v: v**v, 2.0)
        expected = (2.0**2.0) * (np.log(2.0) + 1.0)
        self.assertAlmostEqual(slope, expected, places=5)

    def test_extrema_and_applications(self):
        mod = load_module(
            "05-applications-of-derivatives/src/applications_of_derivatives.py",
            "app_deriv",
        )
        x = sp.Symbol("x", real=True)
        min_pt, max_pt = mod.closed_interval_extrema(10 * x * (2 - sp.log(x)), x, 1, sp.E**2)
        self.assertAlmostEqual(min_pt[1], 0.0, places=6)
        self.assertAlmostEqual(max_pt[1], 10.0 * np.e, places=6)

    def test_riemann_sum_convergence(self):
        mod = load_module("06-integration-and-ftc/src/integration_and_ftc.py", "int_ftc")
        approx = mod.riemann_sum_right(lambda v: 2.0 * v + 1.0, 0.0, 2.0, 10000)
        self.assertAlmostEqual(approx, 6.0, places=3)

    def test_simpson_area_and_disk_volume(self):
        mod = load_module(
            "07-applications-of-integration/src/applications_of_integration.py",
            "app_int",
        )
        area = mod.simpson_integrate(lambda v: (2.0 - v**2) - (-v), -1.0, 2.0, n=200)
        self.assertAlmostEqual(area, 4.5, places=8)
        vol = mod.simpson_integrate(lambda v: np.pi * (np.sqrt(v) - 1.0) ** 2, 1.0, 4.0, n=400)
        self.assertAlmostEqual(vol, 7.0 * np.pi / 6.0, places=6)


if __name__ == "__main__":
    unittest.main()
