import unittest

from cst_concat import appended_zero_realizer, concatenation_correction, concatenation_inverse_lift, stripped_lattice_renewal_data, validate_concatenation
from cst_necklace import necklace_realizers


class TestConcatenation(unittest.TestCase):
    def test_positive_lift_inverse_formula(self):
        a = tuple(map(int, "110111111001111000101010"))
        p = tuple(map(int, "110"))
        data = validate_concatenation(p, a)
        self.assertTrue(data["matches"])
        self.assertEqual(data["x_concat"], 251)

    def test_correction_concatenation(self):
        p = tuple(map(int, "110"))
        a = tuple(map(int, "110111111001111000101010"))
        both = p + a
        self.assertEqual(concatenation_correction(p, a), necklace_realizers(both)[0].q)

    def test_appended_zero_parity_lift(self):
        small = tuple(map(int, "11111011100101111001001111111101010000"))
        data = appended_zero_realizer(small)
        self.assertEqual(data["lift_bit"], 0)
        self.assertEqual(data["x_appended"], 671)

        large = tuple(map(int, "11110101111101011111100111101011000000"))
        data = appended_zero_realizer(large)
        self.assertEqual(data["lift_bit"], 1)
        self.assertEqual(data["x_appended"], 304269432367)

    def test_exhaustive_scan_zero_lift_example(self):
        prefix = tuple(map(int, "11110101111101011111100111101011000000"))
        suffix = tuple(map(int, "110110111111001111000101010"))
        data = concatenation_inverse_lift(prefix, suffix)
        self.assertEqual(data["lift"], 0)
        self.assertEqual(data["x_concat"], 29391525423)

    def test_stripped_lattice_renewal_equation(self):
        prefix = tuple(map(int, "11110101111101011111100111101011000000"))
        suffix = tuple(map(int, "110110111111001111000101010"))
        data = stripped_lattice_renewal_data(prefix, suffix)
        self.assertTrue(data["exact"])
        self.assertEqual(data["epsilon"], 1)
        self.assertEqual(data["suffix_lift"], 0)
        self.assertEqual(data["quotient"], 225)


if __name__ == "__main__":
    unittest.main()
