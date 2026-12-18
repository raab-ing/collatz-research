import json
import unittest
from pathlib import Path


class PrefixMemoryFactorizationTests(unittest.TestCase):
    def test_factorization_validated_through_485(self):
        data = json.loads(Path("data/cst-prefix-memory-factorization.json").read_text())
        self.assertEqual(data["failures"], [])
        rows = {row["length"]: row for row in data["rows"]}
        self.assertEqual(len(rows), 8)
        self.assertAlmostEqual(rows[27]["resonance_abs"], 0.304933171489058, places=12)
        self.assertAlmostEqual(rows[485]["resonance_abs"], 0.135984167445529, places=12)
        for row in rows.values():
            self.assertLess(row["joint_automaton_complex_error"], 2e-9)


if __name__ == "__main__":
    unittest.main()
