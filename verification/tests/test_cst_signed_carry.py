import unittest

from cst_wrap import signed_tail_carry_orbits


class SignedCarryTests(unittest.TestCase):
    def test_negative_carries_do_not_return_on_sparse_short_tails(self):
        for bits in ((1,), (1, 0), (1, 0, 0), (1, 1, 0, 0), (1, 0, 1, 0, 0)):
            rows = signed_tail_carry_orbits(bits, range(-8, 9), 0)
            self.assertFalse(any(row["initial_carry"] < 0 for row in rows))

    def test_positive_returning_orbits_have_nonpositive_weighted_sum(self):
        rows = signed_tail_carry_orbits((1, 0, 0), range(0, 6), 0)
        self.assertTrue(rows)
        self.assertTrue(all(row["weighted_sum"] <= 0 for row in rows))


if __name__ == "__main__":
    unittest.main()
