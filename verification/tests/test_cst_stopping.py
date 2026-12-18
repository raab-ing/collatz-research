import unittest

from cst_lattice import iter_first_crossing_words
from cst_necklace import necklace_realizers
from cst_stopping import survives_word, trajectory_values


class StoppingBridgeTests(unittest.TestCase):
    def test_coefficient_positive_words_survive_proper_prefixes(self):
        for length in range(1, 9):
            for bits in iter_first_crossing_words(length):
                row = necklace_realizers(bits)[0]
                self.assertTrue(survives_word(row.x, bits))
                self.assertEqual(trajectory_values(row.x, length)[-1], row.y)


if __name__ == "__main__":
    unittest.main()
