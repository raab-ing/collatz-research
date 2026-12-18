import unittest

from cst import sigma
from cst_small_seed_verify import (
    accelerated_seed_word,
    non_descent_seed_bound,
    scan_small_seeds,
    scan_small_seeds_pruned,
    zero_defect_memory_linear_bound,
)


class TestSmallSeedVerify(unittest.TestCase):
    def test_known_champions_are_found_with_widened_bounds(self):
        for n, seed, endpoint in [(18, 111, 61), (24, 155, 122), (25, 103, 61), (26, 1639, 1424)]:
            word = accelerated_seed_word(seed, sigma(n))
            self.assertEqual(word.endpoint, endpoint)
            self.assertTrue(word.first_crossing)
            self.assertEqual(len(word.positions), n + 1)

    def test_exact_bounds_have_no_nonascender_hits_low_layers(self):
        for n in [16, 24, 25, 26]:
            hits, bound = scan_small_seeds(n)
            self.assertFalse([w for w in hits if not w.descends])
            self.assertLess(bound, 200)



    def test_zero_defect_correction_is_componentwise_maximum(self):
        from cst import iter_admissible_positions
        from cst_small_seed_verify import zero_defect_correction
        for n in range(1, 8):
            q0 = zero_defect_correction(n)
            self.assertGreaterEqual(q0, max(corr for _, corr in iter_admissible_positions(n)))


    def test_zero_defect_memory_linear_bound(self):
        from cst import power3
        from cst_small_seed_verify import zero_defect_correction
        for n in range(1, 12):
            memory = zero_defect_correction(n) / power3(n + 1)
            self.assertLess(memory, float(zero_defect_memory_linear_bound(n)))


    def test_pruned_scan_matches_unpruned_scan(self):
        for n in [16, 24, 25, 26, 40]:
            slow, bound = scan_small_seeds(n)
            fast, fast_bound = scan_small_seeds_pruned(n)
            self.assertEqual(bound, fast_bound)
            self.assertEqual([(w.seed, w.endpoint, w.positions) for w in slow],
                             [(w.seed, w.endpoint, w.positions) for w in fast])

if __name__ == "__main__":
    unittest.main()
