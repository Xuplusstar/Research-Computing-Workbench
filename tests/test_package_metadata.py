import unittest

import rcw


class PackageMetadataTests(unittest.TestCase):
    def test_package_exposes_current_version(self):
        self.assertEqual(rcw.__version__, "0.1.0")


if __name__ == "__main__":
    unittest.main()
