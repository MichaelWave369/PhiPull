import copy
import unittest
from model.fit_layout import load_dimensions, validate, render_parameters, SCAD


class FitStudyTests(unittest.TestCase):
    def setUp(self):
        self.data = load_dimensions()

    def test_default_clearance(self):
        result = validate(self.data)
        self.assertGreaterEqual(result["radial_gap_mm"], self.data["layout_clearance"])

    def test_base_width_exact_boundary(self):
        collector = self.data["collector"]
        minimum = 2 * (abs(collector["y"]) + collector["diameter"] / 2
                       + self.data["layout_clearance"])
        self.assertEqual(minimum, 192)
        self.data["base"]["width"] = minimum
        validate(self.data)
        self.data["base"]["width"] = minimum - 0.01
        with self.assertRaisesRegex(ValueError, "radial envelope"):
            validate(self.data)

    def test_previous_190mm_base_rejected(self):
        self.data["base"]["width"] = 190
        with self.assertRaisesRegex(ValueError, "radial envelope"):
            validate(self.data)

    def test_generated_file_in_sync(self):
        self.assertEqual(render_parameters(self.data), SCAD.read_text())

    def test_overlap_rejected(self):
        self.data["collector"]["y"] = -40
        with self.assertRaisesRegex(ValueError, "drum envelope"):
            validate(self.data)

    def test_base_interference_rejected(self):
        self.data["capstan"]["z"] = 30
        with self.assertRaisesRegex(ValueError, "above base"):
            validate(self.data)

    def test_side_overhang_rejected(self):
        self.data["collector"]["y"] = 80
        with self.assertRaisesRegex(ValueError, "radial envelope"):
            validate(self.data)

    def test_axial_overhang_rejected(self):
        self.data["capstan"]["x"] = 105
        with self.assertRaisesRegex(ValueError, "axial envelope"):
            validate(self.data)

    def test_bad_dimensions_rejected(self):
        for invalid in (0, -1, float("nan"), float("inf")):
            candidate = copy.deepcopy(self.data)
            candidate["collector"]["diameter"] = invalid
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                validate(candidate)
