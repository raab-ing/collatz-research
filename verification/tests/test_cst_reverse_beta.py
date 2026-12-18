import unittest

from cst_necklace import bits_from_positions
from cst_reverse_beta import enumerate_reverse_margin_orbits, reverse_margin_orbit, reverse_margin_step, unit_interval_residue_pair
from cst_small_seed_verify import accelerated_seed_word
from cst import sigma
from cst_necklace import necklace_realizers
from cst_wrap import wrap_digits


class ReverseBetaTests(unittest.TestCase):
    def test_reverse_margin_step(self):
        self.assertEqual(reverse_margin_step(-2, 0, 0, 13), -4)
        self.assertEqual(reverse_margin_step(-1, 1, 2, 13), 8)

    def test_reverse_reconstructs_champion_margin_orbit(self):
        length = sigma(40)
        bits = bits_from_positions(accelerated_seed_word(4591, length).positions, length)
        rows = necklace_realizers(bits)
        digits = wrap_digits(bits)
        gap = (1 << length) - 3 ** sum(bits)
        zvals = tuple(row.x - row.y for row in rows) + (rows[0].x - rows[0].y,)
        reconstructed = reverse_margin_orbit(bits, digits, zvals[0], gap)
        self.assertEqual(reconstructed[0], zvals[0])

    def test_reverse_enumerator_bounded(self):
        rows = enumerate_reverse_margin_orbits((1, 0), -1, 13, bound=100)
        self.assertTrue(rows)
        self.assertTrue(all(len(row["digits"]) == 2 for row in rows))

    def test_unit_interval_residue_pair(self):
        self.assertEqual(unit_interval_residue_pair(5, 13), (5, -8))
        self.assertEqual(unit_interval_residue_pair(0, 13), (0,))


if __name__ == "__main__":
    unittest.main()
