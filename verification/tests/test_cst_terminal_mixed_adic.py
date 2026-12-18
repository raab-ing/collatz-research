import json
import unittest
from pathlib import Path


class TerminalMixedAdicTests(unittest.TestCase):
    def test_terminal_mixed_adic_certificate(self):
        data = json.loads(Path("data/cst-terminal-mixed-adic.json").read_text())
        self.assertEqual(data["gap_rows_checked"], 779)
        self.assertEqual(sum(row["checked"] for row in data["brute_terminal_memory_validation"]), 9)
        self.assertEqual(data["failures"], [])


if __name__ == "__main__":
    unittest.main()
