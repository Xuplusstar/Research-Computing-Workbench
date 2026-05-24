import math
import unittest

from rcw.optics.geometry import (
    airy_radius_um,
    f_number,
    field_height_mm,
    numerical_aperture_from_f_number,
    rms_spot_radius_mm,
)


class OpticsGeometryTests(unittest.TestCase):
    def test_f_number(self):
        self.assertEqual(f_number(50.0, 25.0), 2.0)

    def test_numerical_aperture_from_f_number(self):
        self.assertEqual(numerical_aperture_from_f_number(2.0), 0.25)

    def test_field_height(self):
        self.assertAlmostEqual(field_height_mm(50.0, 7.5), 50.0 * math.tan(math.radians(7.5)))

    def test_airy_radius(self):
        self.assertAlmostEqual(airy_radius_um(550.0, 2.0), 1.342)

    def test_rms_spot_radius(self):
        result = rms_spot_radius_mm([(3.0, 4.0), (0.0, 0.0)])
        self.assertAlmostEqual(result, math.sqrt(12.5))

    def test_empty_spot_points_rejected(self):
        with self.assertRaises(ValueError):
            rms_spot_radius_mm([])


if __name__ == "__main__":
    unittest.main()

