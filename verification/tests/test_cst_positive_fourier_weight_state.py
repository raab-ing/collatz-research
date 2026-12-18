import json
import unittest

from cst_positive_fourier_weight_state import (
    conditional_critical_count,
    conditional_state_fourier_mp,
    forward_weight_counts,
)
from cst_positive_fourier_conditional import conditional_positive_residue_fourier_mp


class WeightStateFourierTests(unittest.TestCase):
    def test_artifact_summary(self):
        data = json.load(open("data/cst-positive-fourier-weight-state.json"))
        self.assertEqual(data["schema"], "cst-positive-fourier-weight-state/v1")
        self.assertEqual(data["state_count"], 183)
        self.assertEqual(len(data["rows"]), 1098)
        self.assertLess(data["max_sqrt_scaled"], 1.82)
        self.assertIn("mass_weighted_summary", data)

    def test_weight_state_magnitude_matches_prefix(self):
        prefix = (1, 1, 1, 0, 1)
        state = conditional_state_fourier_mp(12, 5, 4, 2, precision=60)
        actual = conditional_positive_residue_fourier_mp(12, prefix, 2, precision=60)
        self.assertAlmostEqual(float(abs(state)), float(abs(actual)), places=12)

    def test_critical_count_small_case(self):
        # Independently checked by exhaustive recursion during artifact generation.
        self.assertEqual(conditional_critical_count(20, 10, 7), 30)
        counts = forward_weight_counts(10)
        self.assertGreater(counts[7], 0)


if __name__ == "__main__":
    unittest.main()
