import json
import unittest
from pathlib import Path


class EndpointCongruenceTests(unittest.TestCase):
    def test_terminal_one_endpoint_mod3(self):
        data = json.loads(Path("data/cst-endpoint-congruence.json").read_text())
        self.assertEqual(data["failures"], [])
        for row in data["rows"]:
            counts = row["endpoint_mod3_counts"]
            self.assertEqual(set(counts), {"2"})
            self.assertEqual(counts["2"], row["checked_terminal_positive_words"])


if __name__ == "__main__":
    unittest.main()
