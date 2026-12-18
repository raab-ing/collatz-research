import unittest

from cst_one_defect import brute_force_one_defect, bezout_lift, one_defect_realizer, valuation_word


class TestOneDefectRealizers(unittest.TestCase):
    def test_formula_matches_brute_force_on_small_grid(self):
        for U in range(1, 5):
            for V in range(1, 5):
                for q in range(2, 6):
                    result = one_defect_realizer(U, q, V)
                    if result.m < 20000:
                        self.assertEqual(
                            brute_force_one_defect(U, q, V, result.m),
                            result.m,
                        )

    def test_exact_valuation_word_and_congruence(self):
        for params in ((11, 5, 5), (5, 4, 1), (3, 8, 4), (10, 5, 5)):
            result = one_defect_realizer(*params)
            word = (1,) * result.U + (result.q,) + (1,) * result.V
            self.assertEqual(valuation_word(result.m, len(word)), word)
            self.assertEqual(
                (3 ** (result.U + 1) * result.A - 1 + (1 << (result.q - 1)))
                % result.modulus,
                0,
            )
            self.assertGreaterEqual(result.valuation, result.q + result.V)


    def test_bezout_lift_matches_direct_formula(self):
        for U in range(1, 8):
            for q in range(2, 8):
                for V in range(1, 8):
                    direct = one_defect_realizer(U, q, V)
                    lift = bezout_lift(U, q, V)
                    self.assertEqual(lift.A, direct.A)
                    self.assertEqual(
                        3 ** (U + 1) * lift.A - (1 << (q - 1)) * lift.y,
                        1,
                    )
                    self.assertEqual((lift.y + 1) % (1 << (V + 1)), 0)
                    if V + 1 <= lift.r:
                        self.assertEqual(lift.t, 0)
                    else:
                        self.assertEqual(lift.t % (1 << lift.r), 0)

    def test_documented_champions_are_saturated_zero_lift_cases(self):
        for params, r in (((11, 5, 5), 6), ((5, 4, 1), 2), ((3, 8, 4), 5), ((4, 12, 2), 3)):
            lift = bezout_lift(*params)
            self.assertEqual(lift.t, 0)
            self.assertEqual(lift.r, r)
            self.assertEqual(params[2] + 1, r)

    def test_documented_champion_values(self):
        champion = one_defect_realizer(11, 5, 5)
        self.assertEqual((champion.m, champion.A), (4095, 1))
        self.assertAlmostEqual(champion.exponent_ratio, 0.5714117969775414, places=12)

        small = one_defect_realizer(5, 4, 1)
        self.assertEqual((small.m, small.A), (63, 1))
        self.assertAlmostEqual(small.exponent_ratio, 0.5977279923499916, places=12)


if __name__ == "__main__":
    unittest.main()
