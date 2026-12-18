import json
import unittest
from pathlib import Path


class EndpointPositivityCertificateTests(unittest.TestCase):
    def test_interval_margin_and_modular_table(self):
        data = json.loads(Path("data/cst-endpoint-positivity-certificate.json").read_text())
        self.assertEqual(data["failures"], [])
        self.assertTrue(data["interval_certificate"]["margin_certified_positive"])
        signs = {row["sum_residue_mod6"]: row["imaginary_sign"] for row in data["modulo27_residue_rows"]}
        self.assertEqual(signs[0], "positive")
        self.assertEqual(signs[1], "zero")
        for residue in (2, 3, 4, 5):
            self.assertEqual(signs[residue], "negative")


if __name__ == "__main__":
    unittest.main()
