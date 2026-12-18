import unittest
from fractions import Fraction

from cst_variable_renewal import (
    fixed_target_renewal_audit,
    fixed_target_seed_certificate,
    verify_fixed_target_seed_certificate,
)


class VariableRenewalCertificateTests(unittest.TestCase):
    def test_exceptional_w27_terminal_certificate(self):
        delta = Fraction((1 << 27) - 3**17, 3**17)
        audit = fixed_target_renewal_audit(251, max_coefficient=1 + delta)
        self.assertEqual(audit["max_positive_prefix_length"], 58)
        self.assertEqual(len(audit["positive_uplift_prefixes"]), 1)
        row = audit["positive_uplift_prefixes"][0]
        self.assertEqual(row["seed"], 239)
        self.assertEqual(row["uplift_length"], 19)
        self.assertEqual(row["uplift_weight"], 12)
        self.assertEqual(row["endpoint"], 244)
        self.assertEqual(row["bits"], "1111011111000101010")
        self.assertEqual(audit["exact_hits"], [])
        self.assertFalse(audit["exact_regeneration_possible"])

    def test_w27_seed_certificate_is_independently_verifiable(self):
        delta = Fraction((1 << 27) - 3**17, 3**17)
        certificate = fixed_target_seed_certificate(251, max_coefficient=1 + delta)
        self.assertTrue(verify_fixed_target_seed_certificate(certificate))
        self.assertEqual(len(certificate["seed_rows"]), 125)
        self.assertEqual(len(certificate["compatible_positive_prefixes"]), 1)
        self.assertEqual(certificate["exact_hits"], [])

    def test_exceptional_chain_compatible_hits(self):
        delta319 = Fraction((1 << 21) - 3**13, 3**13)
        audit319 = fixed_target_renewal_audit(319, max_coefficient=1 + delta319)
        self.assertEqual(
            [(row["seed"], row["uplift_length"], row["bits"]) for row in audit319["exact_hits"]],
            [(251, 6, "110110"), (283, 3, "110")],
        )

        delta283 = Fraction((1 << 24) - 3**15, 3**15)
        audit283 = fixed_target_renewal_audit(283, max_coefficient=1 + delta283)
        self.assertEqual(
            [(row["seed"], row["uplift_length"], row["bits"]) for row in audit283["exact_hits"]],
            [(251, 3, "110")],
        )


if __name__ == "__main__":
    unittest.main()
