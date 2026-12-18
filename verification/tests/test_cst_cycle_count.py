import unittest

from cst_cycle_count import exact_cycle_count, exact_cycle_layer
from cst_word_count import count_first_crossing_words


class TestCycleCount(unittest.TestCase):
    def test_exact_semiconvergent_layers(self):
        for n in [2, 4, 16, 28, 40, 93, 146, 199, 252, 305]:
            self.assertTrue(exact_cycle_layer(n), n)
            self.assertEqual(exact_cycle_count(n), count_first_crossing_words(n)[0], n)

    def test_nonexact_small_layers(self):
        for n in [3, 6, 7, 10, 12, 13]:
            self.assertFalse(exact_cycle_layer(n), n)


if __name__ == "__main__":
    unittest.main()
