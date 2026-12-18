import unittest

from cst_lattice import (
    proper_terminal_suffixes_contract,
    suffix_coefficient,
    admissible_odd_weight,
    iter_first_crossing_words,
    coefficient_prefixes,
    is_coefficient_positive_first_crossing,
    odd_weight_for_length,
    terminal_zero_run,
)


class LatticePathTests(unittest.TestCase):
    def test_coefficient_prefixes(self):
        self.assertEqual(tuple(map(str, coefficient_prefixes((1, 0, 1)))), ("3/2", "3/4", "9/8"))

    def test_first_crossing_requires_terminal_zero_for_small_examples(self):
        for length in range(1, 10):
            for mask in range(1 << length):
                bits = tuple((mask >> (length - 1 - i)) & 1 for i in range(length))
                if is_coefficient_positive_first_crossing(bits):
                    self.assertEqual(bits[-1], 0)
                    self.assertGreaterEqual(terminal_zero_run(bits), 1)

    def test_unique_weight_small_lengths(self):
        expected = {4: (2,), 5: (3,), 7: (4,), 8: (5,)}
        for length, weights in expected.items():
            self.assertEqual(odd_weight_for_length(length), weights)

    def test_exact_unique_admissible_weight(self):
        for length in range(1, 15):
            self.assertEqual((admissible_odd_weight(length),), odd_weight_for_length(length) if odd_weight_for_length(length) else (None,))

    def test_prefix_pruned_generation_matches_bruteforce(self):
        for length in range(1, 11):
            generated = set(iter_first_crossing_words(length))
            brute = set()
            for mask in range(1 << length):
                bits = tuple((mask >> (length - 1 - i)) & 1 for i in range(length))
                if is_coefficient_positive_first_crossing(bits):
                    brute.add(bits)
            self.assertEqual(generated, brute)


    def test_proper_terminal_suffixes_contract(self):
        tested = 0
        for length in range(2, 10):
            for bits in iter_first_crossing_words(length):
                self.assertTrue(proper_terminal_suffixes_contract(bits))
                for start in range(1, len(bits)):
                    num, den = suffix_coefficient(bits, start)
                    self.assertLess(num, den)
                tested += 1
        self.assertGreater(tested, 10)



if __name__ == "__main__":
    unittest.main()
