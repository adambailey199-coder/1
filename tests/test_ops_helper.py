import unittest

from src.ops_helper import clamp


class ClampTests(unittest.TestCase):
    def test_below_lower_bound(self):
        self.assertEqual(clamp(-8, -7, 4), -7)

    def test_equal_to_lower_bound(self):
        self.assertEqual(clamp(-7, -7, 4), -7)

    def test_strictly_inside_bounds(self):
        self.assertEqual(clamp(-2, -7, 4), -2)

    def test_equal_to_upper_bound(self):
        self.assertEqual(clamp(4, -7, 4), 4)

    def test_above_upper_bound(self):
        self.assertEqual(clamp(5, -7, 4), 4)

    def test_equal_bounds(self):
        for value in (1, 2, 3):
            with self.subTest(value=value):
                self.assertEqual(clamp(value, 2, 2), 2)


if __name__ == "__main__":
    unittest.main()
