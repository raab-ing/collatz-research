import json
import unittest
from pathlib import Path


class TerminalGapDecompositionTests(unittest.TestCase):
    def test_exact_partition_on_strict_layers(self):
        data = json.loads(Path("data/cst-terminal-gap-decomposition.json").read_text())
        self.assertEqual(data["failures"], [])
        self.assertGreaterEqual(len(data["rows"]), 10)
        for row in data["rows"]:
            self.assertEqual(row["decomposition_total"], row["critical_population"])


if __name__ == "__main__":
    unittest.main()
