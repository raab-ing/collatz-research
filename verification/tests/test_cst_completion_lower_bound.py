import json
import unittest
from pathlib import Path

from cst_completion_lower_bound import positive_state, validate_free_choice_state


class CompletionLowerBoundTests(unittest.TestCase):
    def test_artifact_zero_failures(self):
        data = json.loads(Path("data/cst-completion-lower-bound-110.json").read_text())
        self.assertEqual(data["failures"], [])
        self.assertGreaterEqual(data["validated_rows"], 900)

    def test_block_end_power_arithmetic_examples(self):
        for r, w in [(1, 1), (3, 2), (10, 7), (149, 95)]:
            self.assertTrue(positive_state(r, w))
            self.assertTrue(positive_state(r + 3, w + 2))
            self.assertTrue(positive_state(r + 3, w + 3))

    def test_free_choice_validation(self):
        for free_bits in ([0, 0, 0], [1, 0, 1], [1, 1, 1]):
            row = validate_free_choice_state(10, 7, 9, free_bits)
            self.assertTrue(row["ok"])


if __name__ == "__main__":
    unittest.main()
