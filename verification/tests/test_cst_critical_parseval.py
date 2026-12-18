import json
import unittest
from pathlib import Path


class CriticalParsevalTests(unittest.TestCase):
    def test_artifact(self):
        data = json.loads(Path("data/cst-critical-parseval.json").read_text())
        self.assertEqual(data["failures"], [])
        for row in data["rows"]:
            self.assertEqual(row["odd_energy"], row["predicted_odd_energy"])
            self.assertEqual(row["even_energy"], row["predicted_even_energy"])
            self.assertEqual(row["antipodal_pairs"], 0)
        self.assertEqual(data["conditional_failures"], [])
        self.assertGreaterEqual(len(data["conditional_rows"]), 10)


if __name__ == "__main__":
    unittest.main()
