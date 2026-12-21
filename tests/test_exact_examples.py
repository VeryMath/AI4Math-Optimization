from pathlib import Path
import runpy
import unittest

from sympy import Matrix, Rational, diag, eye


SKILLS = Path(__file__).resolve().parents[1] / "skills"


class ExactTests(unittest.TestCase):
    def test_qp_and_prox(self):
        module = runpy.run_path(str(SKILLS / "optimization-derivation/scripts/derive.py"), run_name="__main__")
        solve = module["equality_qp"]
        x, dual, value = solve(diag(3, 2), [-1, 0], [[2, -1]], [1])
        self.assertEqual((x, dual, value), (Matrix([5, -1])/11, Matrix([-2])/11, Rational(-3,22)))
        self.assertEqual(module["prox_abs"](-2, 2), 0)
        with self.assertRaises(ValueError):
            solve(diag(0, 1), [-1, 0], [[2, -1]], [1])

    def test_change_of_metric(self):
        check = runpy.run_path(str(SKILLS / "convergence-analysis/scripts/metric.py"), run_name="__main__")["contraction"]
        a = Matrix([[1, 4], [0, 1]]) / 2
        self.assertFalse(check(a, eye(2))[0])
        verified, gap = check(a, diag(1, 16))
        self.assertTrue(verified)
        self.assertEqual(gap.det(), 5)
