import unittest
from rolling_stats import RollingStats


class TestRollingStats(unittest.TestCase):
    def test_rolls_out_old(self):
        stats = RollingStats(3)
        for x in [10, 2, 4, 6]:
            stats.add(x)
        self.assertEqual(stats.count, 3)
        self.assertEqual(stats.total, 12)
        self.assertEqual(stats.mean, 4)
        self.assertEqual(stats.minimum, 2)
        self.assertEqual(stats.maximum, 6)

    def test_equal_extrema(self):
        stats = RollingStats(2).add(1).add(1).add(3)
        self.assertEqual(stats.minimum, 1)
        stats.add(2)
        self.assertEqual(stats.minimum, 2)
        self.assertEqual(stats.maximum, 3)

    def test_initial_and_partial(self):
        stats = RollingStats(5)
        self.assertIsNone(stats.mean)
        self.assertIsNone(stats.minimum)
        stats.add(7)
        self.assertEqual(stats.mean, 7)
        self.assertEqual(stats.maximum, 7)

    def test_single_width(self):
        stats = RollingStats(1).add(-10).add(5)
        self.assertEqual(stats.minimum, 5)
        self.assertEqual(stats.maximum, 5)

    def test_invalid(self):
        with self.assertRaises(ValueError):
            RollingStats(0)
        with self.assertRaises(ValueError):
            RollingStats(2).add(float("inf"))

    def test_reference(self):
        values = [3, -1, 5, 5, -8, 2, -1, 7, 2]
        stats = RollingStats(4)
        for i, x in enumerate(values):
            stats.add(x)
            expected = values[max(0, i-3):i+1]
            self.assertEqual(stats.minimum, min(expected))
            self.assertEqual(stats.maximum, max(expected))
            self.assertAlmostEqual(stats.mean, sum(expected)/len(expected))


if __name__ == "__main__":
    unittest.main()
