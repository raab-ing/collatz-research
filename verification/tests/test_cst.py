import unittest

from cst import analyze_layer, canonical_classes, iter_admissible_positions, kappa, power3, sigma


class TestCoefficientStoppingLayers(unittest.TestCase):
    def test_kappa_and_sigma_small_values(self):
        self.assertEqual([kappa(i) for i in range(1, 8)], [1, 3, 4, 6, 7, 9, 11])
        self.assertEqual([sigma(n) for n in range(1, 8)], [4, 5, 7, 8, 10, 12, 13])

    def test_admissible_counts_match_oeis_prefix(self):
        expected = [1, 2, 3, 7, 12, 30, 85, 173]
        for n, count in enumerate(expected, start=1):
            self.assertEqual(sum(1 for _ in iter_admissible_positions(n)), count)

    def test_small_canonical_classes(self):
        self.assertEqual([row[0] for row in canonical_classes(1)], [3])
        self.assertEqual({row[0] for row in canonical_classes(2)}, {11, 23})
        self.assertEqual({row[0] for row in canonical_classes(3)}, {7, 15, 59})

    def test_canonical_descent_through_layer_eight(self):
        for n in range(1, 9):
            stats = analyze_layer(n)
            self.assertEqual(stats.count, stats.descent_count)
            self.assertEqual(stats.fixed_count, 0)
            self.assertEqual(stats.ascent_count, 0)

    def test_affine_equation_holds_for_samples(self):
        for n in range(1, 6):
            modulus = 1 << sigma(n)
            power = power3(n + 1)
            for x, positions, y, additive_sum in canonical_classes(n, limit=10):
                self.assertEqual(power * x + additive_sum, modulus * y)
                self.assertEqual(len(positions), n + 1)


if __name__ == "__main__":
    unittest.main()
