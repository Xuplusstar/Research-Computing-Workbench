import tempfile
import unittest
from pathlib import Path

from rcw.runner import run_task


class RunnerTests(unittest.TestCase):
    def test_run_task_writes_outputs(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            result = run_task(
                {
                    "task_name": "demo",
                    "output_dir": "outputs/demo",
                    "database_path": "outputs/rcw.sqlite",
                    "optics": {
                        "focal_length_mm": 50.0,
                        "aperture_diameter_mm": 25.0,
                        "field_angle_deg": 7.5,
                        "wavelength_nm": 550.0,
                    },
                },
                base_dir=root,
            )
            self.assertTrue((result.output_dir / "summary.json").exists())
            self.assertTrue((result.output_dir / "report.md").exists())
            self.assertEqual(result.summary["metrics"]["f_number"], 2.0)


if __name__ == "__main__":
    unittest.main()

