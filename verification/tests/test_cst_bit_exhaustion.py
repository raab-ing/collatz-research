import unittest

from cst_bit_exhaustion import bit_exhaustion_data, word_affine


class TestBitExhaustion(unittest.TestCase):
    def test_identity_across_small_dyadic_shells(self):
        for K in range(2, 9):
            for offset in range(0, min(1 << K, 37)):
                y0 = (1 << K) + offset
                data = bit_exhaustion_data(y0, K, 4)
                self.assertEqual(data.endpoint % (1 << 4), data.modular_rhs)
                self.assertEqual(data.lifted_u % (1 << K), data.u)
                self.assertLess(data.upper_digits, 1 << 4)

    def test_documented_form_for_examples(self):
        for y0, K in ((27, 4), (47, 5), (63, 5), (91, 6)):
            for M in (1, 3, 6):
                data = bit_exhaustion_data(y0, K, M)
                self.assertEqual(data.modular_endpoint, data.modular_rhs)

    def test_word_affine_correction_recurrence(self):
        # bits positions zero, two, and three: C=3^2*1+3*4+8=29, weight 3.
        self.assertEqual(word_affine([1, 0, 1, 1, 0]), (3, 29))


if __name__ == "__main__":
    unittest.main()
