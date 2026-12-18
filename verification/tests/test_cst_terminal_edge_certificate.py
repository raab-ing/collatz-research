import json
import unittest
from pathlib import Path


class TerminalEdgeCertificateTests(unittest.TestCase):
    def test_terminal_edge_margin_is_certified_positive(self):
        data = json.loads(Path("data/cst-terminal-edge-certificate.json").read_text())
        self.assertEqual(data["failures"], [])
        cert = data["certificate"]
        self.assertTrue(cert["margin_certified_positive"])
        self.assertTrue(cert["dominant_monotonicity"]["certified_positive"])
        self.assertEqual(cert["closed_form_validation_failures"], [])
        self.assertGreater(float(cert["margin_interval"][0]), 0.089)


if __name__ == "__main__":
    unittest.main()
