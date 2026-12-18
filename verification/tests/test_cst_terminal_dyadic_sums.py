import json
import unittest
from pathlib import Path


class TerminalDyadicSumTests(unittest.TestCase):
    def test_exact_closed_form_certificate(self):
        data = json.loads(Path("data/cst-terminal-dyadic-sums.json").read_text())
        self.assertEqual(data["failures"], [])
        self.assertEqual(len(data["rows"]), 58)
        self.assertLess(data["ninth_root_period_sum_abs"], 2e-12)
        row3 = next(row for row in data["rows"] if row["s"] == 3)
        self.assertAlmostEqual(row3["closed_abs"], 0.923879533, places=8)


if __name__ == "__main__":
    unittest.main()
