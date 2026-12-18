import json
import unittest

from cst_positive_fourier_dyadic import direct_fourier, even_frequency_parent_sum


class PositiveFourierDyadicTests(unittest.TestCase):
    def test_artifact_max_difference_is_zero_to_double_precision(self):
        data = json.load(open("data/cst-positive-fourier-even-recursion.json"))
        self.assertEqual(data["schema"], "cst-positive-fourier-even-recursion/v1")
        self.assertLess(data["max_abs_difference"], 1e-10)
        self.assertGreaterEqual(len(data["rows"]), 20)

    def test_independent_length_10_case(self):
        for c in (1, 3):
            lhs = direct_fourier(10, 2 * c)
            rhs, counts = even_frequency_parent_sum(10, c)
            self.assertLess(abs(lhs - rhs), 1e-9)
        self.assertGreater(counts[2], 0)
        self.assertGreater(counts[1], 0)


if __name__ == "__main__":
    unittest.main()
