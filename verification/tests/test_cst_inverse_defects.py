import unittest

from cst_inverse_defects import defect_realizer_congruence
from cst_lattice import iter_first_crossing_words
from cst_necklace import bits_from_positions


class InverseDefectTests(unittest.TestCase):
    def test_defect_realizer_congruence(self):
        for bits in iter_first_crossing_words(8):
            positions = tuple(i for i, bit in enumerate(bits) if bit)
            row = defect_realizer_congruence(positions)
            self.assertTrue(row["matches"])


if __name__ == "__main__":
    unittest.main()
