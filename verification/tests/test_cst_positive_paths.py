import unittest

from cst_positive_paths import positive_prefix_counts


class PositivePathCountTests(unittest.TestCase):
    def test_exact_small_counts(self):
        counts = positive_prefix_counts(38)
        self.assertEqual(counts[9], 64)
        self.assertEqual(counts[19], 27328)
        self.assertEqual(counts[37], 1934757182)


if __name__ == "__main__":
    unittest.main()
