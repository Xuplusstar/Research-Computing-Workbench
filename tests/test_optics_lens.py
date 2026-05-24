import unittest

from rcw.optics.lens import thin_lens_image_distance_mm, thin_lens_magnification


class OpticsLensTests(unittest.TestCase):
    def test_thin_lens_image_distance_for_real_object(self):
        self.assertAlmostEqual(thin_lens_image_distance_mm(50.0, 200.0), 200.0 / 3.0)

    def test_thin_lens_magnification_uses_sign_convention(self):
        self.assertAlmostEqual(thin_lens_magnification(200.0, 200.0 / 3.0), -1.0 / 3.0)

    def test_thin_lens_rejects_object_at_focal_plane(self):
        with self.assertRaisesRegex(ValueError, "object_distance_mm must not equal focal_length_mm"):
            thin_lens_image_distance_mm(50.0, 50.0)


if __name__ == "__main__":
    unittest.main()
