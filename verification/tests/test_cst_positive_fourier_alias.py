import json
import unittest

from cst_positive_fourier import positive_residue_fourier


class PositiveFourierAliasTests(unittest.TestCase):
    def test_artifact(self):
        data = json.load(open("data/cst-positive-fourier-alias.json"))
        self.assertEqual(data["schema"], "cst-positive-fourier-alias/v1")
        self.assertLess(data["max_abs_defect"], 1e-11)
        self.assertEqual(len(data["rows"]), 45)

    def test_independent_alias_case(self):
        L = 10
        a = 3
        s = positive_residue_fourier(L, a)
        neg = positive_residue_fourier(L, (1 << (L - 1)) - a)
        edge = positive_residue_fourier(L, (1 << (L - 2)) + a)
        self.assertLess(abs(neg + s.conjugate()), 1e-10)
        self.assertLess(abs(edge + 1j * s), 1e-10)


if __name__ == "__main__":
    unittest.main()
