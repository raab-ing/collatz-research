import unittest

from cst import iter_admissible_positions, sigma
from cst_necklace import bits_from_positions, necklace_realizers


class TestNecklace(unittest.TestCase):
    def test_forward_iterate_congruence(self):
        for n in [5, 8]:
            k = sigma(n)
            for positions, _q in list(iter_admissible_positions(n))[:15]:
                bits = bits_from_positions(tuple(positions), k)
                rows = necklace_realizers(bits)
                self.assertEqual(len(rows), k)
                for row in rows[1:]:
                    remaining = k - row.rotation
                    self.assertEqual(
                        (row.x - row.forward_iterate) % (1 << remaining),
                        0,
                    )

    def test_initial_positive_rotation_is_necklace_memory_minimum(self):
        # Regression cross-check: q is minimized at rotation zero in these orbits.
        for n in [5, 8]:
            k = sigma(n)
            for positions, _q in list(iter_admissible_positions(n))[:10]:
                rows = necklace_realizers(bits_from_positions(tuple(positions), k))
                self.assertEqual(rows[0].q, min(row.q for row in rows))


if __name__ == "__main__":
    unittest.main()
