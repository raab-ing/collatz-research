import unittest

from cst_charge import charge_chain, crossing_segment


class ChargeTransportTests(unittest.TestCase):
    def test_crossing_segment_charge_identity(self):
        row = crossing_segment(4591)
        modulus = 1 << row["length"]
        self.assertEqual(row["initial_charge"], modulus * row["initial_margin"])
        self.assertEqual(
            modulus * row["endpoint_charge"],
            (3 ** row["weight"]) * row["initial_charge"],
        )

    def test_regenerated_chain_fields(self):
        rows = charge_chain(4591, 3)
        self.assertEqual(rows[1]["x"], rows[0]["endpoint"])
        self.assertIn("regeneration_jump", rows[1])


if __name__ == "__main__":
    unittest.main()
