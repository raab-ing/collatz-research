import unittest

from cst_symbolic import inverse_parity_word, parity_vector, parity_vector_permutation_rows


class SymbolicParityTests(unittest.TestCase):
    def test_inverse_parity_word_round_trip(self):
        for bits in ((0,), (1,), (1, 0), (0, 1), (1, 1, 0, 1, 0), (0, 1, 1, 0, 0, 1)):
            residue, modulus = inverse_parity_word(bits)
            self.assertEqual(modulus, 1 << len(bits))
            self.assertEqual(parity_vector(residue, len(bits)), tuple(bits))

    def test_parity_vector_permutation(self):
        for length in range(1, 9):
            rows = parity_vector_permutation_rows(length)
            self.assertEqual(len(rows), 1 << length)
            self.assertEqual(len({word for _x, word in rows}), 1 << length)


if __name__ == "__main__":
    unittest.main()
