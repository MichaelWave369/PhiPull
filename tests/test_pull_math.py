import math
import unittest
from model.pull_math import ideal_pull


class PullMathTests(unittest.TestCase):
    def test_known_case(self):
        force, speed = ideal_pull(1.0, 0.025, 60)
        self.assertAlmostEqual(force, 40)
        self.assertAlmostEqual(speed, 0.05 * math.pi)

    def test_radius_tradeoff(self):
        f1, v1 = ideal_pull(1, 0.02, 60)
        f2, v2 = ideal_pull(1, 0.04, 60)
        self.assertAlmostEqual(f1, 2*f2)
        self.assertAlmostEqual(v2, 2*v1)

    def test_tail_load(self):
        self.assertAlmostEqual(ideal_pull(1, 0.025, 60, 5)[0], 45)

    def test_zero_speed(self):
        self.assertEqual(ideal_pull(1, 0.025, 0)[1], 0)

    def test_invalid(self):
        for args in [(0, .02, 60), (1, 0, 60), (1, .02, -1),
                     (1, .02, 60, -1), (math.nan, .02, 60),
                     (1, math.inf, 60), (1, .02, math.inf),
                     (1, .02, 60, math.nan)]:
            with self.subTest(args=args), self.assertRaises(ValueError):
                ideal_pull(*args)
