import json
import unittest

from cst_conditional_critical_bijection import critical_bijection_rows, inverse_residue


class ConditionalCriticalBijectionTests(unittest.TestCase):
    def test_artifact(self):
        data = json.load(open("data/cst-conditional-critical-bijection.json"))
        self.assertEqual(data["schema"], "cst-conditional-critical-bijection/v1")
        self.assertEqual(data["failures"], [])
        counts = {row["length"]: row["parent_count"] for row in data["rows"]}
        self.assertEqual(counts[8], 7)
        self.assertEqual(counts[9], 0)
        self.assertEqual(counts[12], 30)

    def test_independent_residue_shift(self):
        row = critical_bijection_rows(8)
        first = row["rows"][0]
        parent = tuple(map(int, first["parent"]))
        w = sum(parent)
        modulus = 1 << 8
        x0 = inverse_residue(parent + (0,), modulus)
        x1 = inverse_residue(parent + (1,), modulus)
        shift = (-(1 << 7) * pow(3, -(w + 1), modulus)) % modulus
        self.assertEqual((x1 - x0) % modulus, shift)


if __name__ == "__main__":
    unittest.main()
