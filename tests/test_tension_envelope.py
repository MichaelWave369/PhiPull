import itertools
import math
import unittest

from model.tension_envelope import (
    Interval, static_envelope, static_headroom, traction_log_margin,
)


class TensionEnvelopeTests(unittest.TestCase):
    def scenario(self, **changes):
        data = dict(shaft_torque_nm=Interval(0.1, 0.2),
                    radius_m=Interval(0.02, 0.04),
                    shaft_rpm=Interval(0, 60),
                    tail_n=Interval(1, 3))
        data.update(changes)
        return static_envelope(**data)

    def test_all_corners(self):
        result = self.scenario()
        forces, speeds = [], []
        for torque, radius, rpm, tail in itertools.product(
                (0.1, 0.2), (0.02, 0.04), (0, 60), (1, 3)):
            forces.append(torque / radius + tail)
            speeds.append(2 * math.pi * radius * rpm / 60)
        self.assertEqual(result.incoming_n, Interval(min(forces), max(forces)))
        self.assertEqual(result.line_speed_m_s, Interval(min(speeds), max(speeds)))

    def test_tail_tension_additive(self):
        a = self.scenario(tail_n=Interval(0, 0))
        b = self.scenario(tail_n=Interval(5, 5))
        self.assertAlmostEqual(b.incoming_n.high - a.incoming_n.high, 5)

    def test_smaller_radius_increases_force(self):
        a = self.scenario(radius_m=Interval(0.03, 0.04))
        b = self.scenario(radius_m=Interval(0.02, 0.04))
        self.assertGreater(b.incoming_n.high, a.incoming_n.high)

    def test_zero_torque_and_speed(self):
        a = self.scenario(shaft_torque_nm=Interval(0, 0),
                          shaft_rpm=Interval(0, 0))
        self.assertEqual(a.incoming_n, Interval(1, 3))
        self.assertEqual(a.line_speed_m_s, Interval(0, 0))

    def test_invalid_intervals(self):
        for low, high in [(2, 1), (-1, 2), (0, math.inf),
                          (math.nan, 2), (True, 2), ("1", 2)]:
            with self.subTest(low=low, high=high), self.assertRaises(ValueError):
                Interval(low, high)

    def test_zero_radius(self):
        with self.assertRaises(ValueError):
            self.scenario(radius_m=Interval(0, 1))

    def test_nonfinite_force_rejected(self):
        with self.assertRaises(ValueError):
            self.scenario(shaft_torque_nm=Interval(1e308, 1e308),
                          radius_m=Interval(0.001, 0.001))

    def test_traction_boundary(self):
        a = traction_log_margin(incoming_n=10, tail_n=2,
                                friction=math.log(5), contact_rad=1)
        self.assertAlmostEqual(a, 0)

    def test_traction_deficit(self):
        self.assertLess(traction_log_margin(incoming_n=10, tail_n=2,
                                            friction=0, contact_rad=1), 0)

    def test_traction_invalid(self):
        for incoming, tail, friction, angle in [
            (10, 0, 1, 1), (1, 2, 1, 1), (10, 2, -1, 1),
            (10, 2, 1, math.inf), (10, 2, 1e308, 1e308),
        ]:
            with self.subTest(values=(incoming, tail, friction, angle)), self.assertRaises(ValueError):
                traction_log_margin(incoming_n=incoming, tail_n=tail,
                                    friction=friction, contact_rad=angle)

    def test_static_headroom_signed(self):
        result = self.scenario()
        self.assertEqual(static_headroom(comparison_n=13, envelope=result), 0)
        self.assertEqual(static_headroom(comparison_n=10, envelope=result), -3)
        self.assertEqual(static_headroom(comparison_n=15, envelope=result), 2)
