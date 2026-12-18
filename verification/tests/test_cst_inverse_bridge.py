import json
import unittest
from fractions import Fraction

from cst_inverse_bridge import audit_layer


class InverseBridgeAuditTests(unittest.TestCase):
    def test_artifact(self):
        data = json.load(open("data/cst-inverse-bridge-audit.json"))
        self.assertEqual(data["schema"], "cst-inverse-bridge-audit/v1")
        self.assertEqual(data["failure_count"], 0)
        self.assertEqual(len(data["rows"]), 12)
        row12 = data["rows"][-1]
        self.assertEqual(row12["weight"], 13)
        self.assertEqual(row12["count"], 8045)
        self.assertTrue(row12["zero_lift_forced_by_audit_scale"])

    def test_independent_layer8_arithmetic(self):
        row = audit_layer(8)
        self.assertEqual(row["failure_count"], 0)
        self.assertEqual(row["length"], 15)
        self.assertEqual(row["weight"], 9)
        self.assertEqual(row["count"], 173)
        self.assertLess(row["max_memory_over_weight"], 0.5)
        self.assertGreater(row["delta_over_zero_lift_threshold"], 1)


if __name__ == "__main__":
    unittest.main()
