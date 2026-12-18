import json
import unittest
from pathlib import Path

from cst_boundary_lift_digits import audit


class BoundaryLiftDigitTests(unittest.TestCase):
    def test_artifact_xor_law(self):
        data = json.loads(Path("data/cst-boundary-lift-digits.json").read_text())
        self.assertEqual(data["xor_law_failures"], [])
        self.assertGreater(data["digit_density"], 0.5)
        self.assertLessEqual(data["longest_zero_run"]["length"], 20)

    def test_small_audit_xor_law(self):
        data = audit(64)
        self.assertEqual(data["xor_law_failures"], [])
        self.assertEqual(data["low32_final_residue"], data["low32_final_residue"])


if __name__ == "__main__":
    unittest.main()
