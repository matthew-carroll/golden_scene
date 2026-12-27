import unittest

import golden_scene


class TestGoldenScene(unittest.TestCase):
    def test_exports_package_version(self) -> None:
        self.assertEqual(golden_scene.__version__, "0.0.1")


if __name__ == "__main__":
    unittest.main()
