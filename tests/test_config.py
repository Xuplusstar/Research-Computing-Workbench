import json
import tempfile
import unittest
from pathlib import Path

from rcw.config import ConfigError, load_config


class ConfigTests(unittest.TestCase):
    def test_load_json_config(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "task.json"
            path.write_text(json.dumps({"task_name": "demo"}), encoding="utf-8")
            self.assertEqual(load_config(path)["task_name"], "demo")

    def test_missing_task_name_is_invalid(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "task.json"
            path.write_text("{}", encoding="utf-8")
            with self.assertRaises(ConfigError):
                load_config(path)

    def test_optics_requires_focal_length(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "task.json"
            path.write_text(
                json.dumps(
                    {
                        "task_name": "bad_optics",
                        "optics": {"aperture_diameter_mm": 25.0},
                    }
                ),
                encoding="utf-8",
            )
            with self.assertRaisesRegex(ConfigError, "optics.focal_length_mm is required"):
                load_config(path)

    def test_optics_rejects_non_positive_wavelength(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "task.json"
            path.write_text(
                json.dumps(
                    {
                        "task_name": "bad_optics",
                        "optics": {
                            "focal_length_mm": 50.0,
                            "aperture_diameter_mm": 25.0,
                            "wavelength_nm": 0,
                        },
                    }
                ),
                encoding="utf-8",
            )
            with self.assertRaisesRegex(ConfigError, "optics.wavelength_nm must be positive"):
                load_config(path)

    def test_spot_points_must_be_coordinate_pairs(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "task.json"
            path.write_text(
                json.dumps(
                    {
                        "task_name": "bad_optics",
                        "optics": {
                            "focal_length_mm": 50.0,
                            "aperture_diameter_mm": 25.0,
                            "spot_points_mm": [[0.0, 1.0, 2.0]],
                        },
                    }
                ),
                encoding="utf-8",
            )
            with self.assertRaisesRegex(
                ConfigError, "optics.spot_points_mm\\[0\\] must contain exactly two numbers"
            ):
                load_config(path)


if __name__ == "__main__":
    unittest.main()
