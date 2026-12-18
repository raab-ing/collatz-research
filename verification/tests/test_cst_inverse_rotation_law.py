import json
import unittest

from cst_inverse_rotation_law import inverse_residue, parity_bits, rotate_left


class InverseResidueRotationLawTests(unittest.TestCase):
    def test_exhaustive_artifact_has_no_failures(self):
        data = json.load(open("data/cst-inverse-residue-rotation-law.json"))
        self.assertEqual(data["schema"], "cst-inverse-residue-rotation-law/v1")
        self.assertEqual(data["total_inverse_word_failures"], 0)
        self.assertEqual(data["total_rotation_congruence_failures"], 0)
        self.assertEqual(len(data["rows"]), 11)
        self.assertTrue(all(row["rotation_congruence_failures"] == 0 for row in data["rows"]))

    def test_rotation_law_on_independent_samples(self):
        for length, seed in [(8, 27), (10, 703), (12, 4095)]:
            bits = parity_bits(seed, length)
            x = inverse_residue(bits)
            rotated = rotate_left(bits)
            xr = inverse_residue(rotated)
            bit = bits[0]
            self.assertEqual((2 * xr - (3 ** bit) * x - bit) % (1 << length), 0)
            base = ((3 ** bit) * x + bit) // 2 % (1 << (length - 1))
            self.assertEqual(xr % (1 << (length - 1)), base)


if __name__ == "__main__":
    unittest.main()
