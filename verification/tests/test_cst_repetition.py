import unittest

from cst_repetition import repetition_data


class TestRepetition(unittest.TestCase):
    def test_noncoprime_factorizations(self):
        for weight, length in [(16, 26), (15, 24), (20, 32)]:
            data = repetition_data(weight, length)
            self.assertGreater(data.repetitions, 1)
            self.assertTrue(data.correction_factorizes)
            self.assertTrue(data.denominator_factorizes)
            self.assertEqual(
                data.mechanical_correction * data.primitive_denominator,
                data.primitive_correction * data.denominator,
            )

    def test_layer_fifteen_values(self):
        data = repetition_data(16, 26)
        self.assertEqual(data.repetitions, 2)
        self.assertEqual((data.primitive_weight, data.primitive_length), (8, 13))
        self.assertEqual(data.transfer, 14753)
        self.assertEqual(data.primitive_denominator, 1631)
        self.assertEqual(data.primitive_correction, 14501)


if __name__ == "__main__":
    unittest.main()
