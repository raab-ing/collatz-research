import json
import unittest
from pathlib import Path

from cst_critical_saturation import saturation_parameters, validate_state
from cst_positive_fourier_weight_state import conditional_critical_count


class CriticalSaturationTests(unittest.TestCase):
    def test_artifact_zero_failures(self):
        data = json.loads(Path("data/cst-critical-saturation.json").read_text())
        self.assertEqual(data["failures"], [])
        self.assertEqual(data["state_count"], 123)

    def test_parameter_arithmetic(self):
        for w, s in [(1, 1), (2, 3), (7, 11), (12, 19)]:
            row = saturation_parameters(w)
            self.assertEqual(row["parent_length"], s)
            self.assertEqual(row["critical_weight"], w + 1)

    def test_examples(self):
        for r, w, L in [(1, 1, 2), (3, 2, 4), (10, 7, 12), (12, 12, 20)]:
            self.assertEqual(conditional_critical_count(L, r, w), 1)
            self.assertEqual(validate_state(r, w)["failures"], [])


if __name__ == "__main__":
    unittest.main()
