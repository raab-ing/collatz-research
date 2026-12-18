import json
import unittest
from pathlib import Path

from cst_critical_rigidity import rigid_parameters, rigid_word, validate_rigid_row
from cst_positive_fourier_weight_state import conditional_critical_count


class CriticalRigidityTests(unittest.TestCase):
    def test_artifact_zero_failures(self):
        data = json.loads(Path("data/cst-critical-rigidity.json").read_text())
        self.assertEqual(data["failures"], [])
        self.assertEqual(data["fourier_failures"], [])
        self.assertGreaterEqual(data["max_depth"], 29)

    def test_exact_rigid_examples(self):
        for r, L in [(1, 2), (2, 4), (4, 7), (7, 12), (12, 20)]:
            params = rigid_parameters(r)
            self.assertEqual(params["final_length"], L)
            self.assertEqual(conditional_critical_count(L, r, r), 1)
            row = validate_rigid_row(r)
            self.assertEqual(row["failures"], [])

    def test_rigid_word_shape(self):
        self.assertEqual(rigid_word(rigid_parameters(7)), [1] * 7 + [0] * 4 + [1])


if __name__ == "__main__":
    unittest.main()
