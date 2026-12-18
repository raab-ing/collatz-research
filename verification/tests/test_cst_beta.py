import unittest

from cst_beta import separation_certified, negative_double_wrap_exits_unit_interval, beta_step, negative_to_positive_digit, positive_to_negative_digit


class BetaSignGeometryTests(unittest.TestCase):
    def test_positive_to_negative_requires_odd_downward_threshold_crossing(self):
        self.assertTrue(positive_to_negative_digit(0.2, 1, 1))
        self.assertTrue(positive_to_negative_digit(0.6, 1, 2))
        self.assertFalse(positive_to_negative_digit(0.2, 0, -1))
        self.assertFalse(positive_to_negative_digit(0.4, 1, 1))

    def test_negative_to_positive_requires_upward_digit(self):
        self.assertTrue(negative_to_positive_digit(-0.01, 1, -1))
        self.assertTrue(negative_to_positive_digit(-0.01, 0, -1))
        self.assertFalse(negative_to_positive_digit(-0.01, 1, 0))
        self.assertFalse(negative_to_positive_digit(-0.01, 0, 0))

    def test_exit_jump_is_modulus_scale(self):
        self.assertGreater(beta_step(-0.001, 1, -1), 0.49)
        self.assertGreater(beta_step(-0.001, 0, -1), 0.49)


    def test_separation_certificate_on_champion_layers(self):
        from cst_visualize import champion_bits
        for n, x in [(40, 4591), (93, 432923), (146, 28290175)]:
            self.assertTrue(separation_certified(champion_bits(n, x)))

    def test_negative_double_wrap_exits_unit_interval(self):
        self.assertTrue(negative_double_wrap_exits_unit_interval(-1, 100))
        z_next = (3 * -1 - 2 * 100) // 2
        self.assertLess(3 * -1 - 2 * 100, -2 * 100)
        self.assertFalse(negative_double_wrap_exits_unit_interval(1, 100))



    def test_negative_rotation_census_small_lengths(self):
        from cst_lattice import iter_first_crossing_words
        from cst_necklace import necklace_realizers

        def negative_positions(bits):
            return tuple(i for i, row in enumerate(necklace_realizers(bits)) if row.x - row.y < 0)

        self.assertFalse(separation_certified((1, 1, 0, 1, 0)))
        self.assertEqual(negative_positions((1, 1, 0, 1, 0)), (1,))
        certified_words = 0
        for length in (10, 12):
            for bits in iter_first_crossing_words(length):
                self.assertTrue(separation_certified(bits))
                self.assertEqual(negative_positions(bits), ())
                certified_words += 1
        self.assertEqual(certified_words, 42)



if __name__ == "__main__":
    unittest.main()
