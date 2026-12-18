import unittest

from cst import power3, sigma
from cst_small_seed_verify import zero_defect_correction
from cst_tail import ascent_margin_roof, rigid_consumed_weight, safe_consumed_weight, tail_localization


class TestTail(unittest.TestCase):
    def test_exact_safe_weight_definition(self):
        for n in [16, 40, 93]:
            d = n + 1
            k = sigma(n)
            gap = (1 << k) - power3(d)
            bound = ascent_margin_roof(n)
            self.assertEqual(bound, zero_defect_correction(n) // (1 << k))
            safe = safe_consumed_weight(n)
            self.assertLess(power3(safe) * bound, gap)
            if safe + 1 <= d:
                self.assertGreaterEqual(power3(safe + 1) * bound, gap)

    def test_tail_is_small_on_stress_layers(self):
        rows = {n: tail_localization(n) for n in [16, 40, 93, 146, 199, 252, 305]}
        self.assertEqual(rows[16]["remaining_odd_tail_bound"], 5)
        self.assertEqual(rows[40]["remaining_odd_tail_bound"], 7)
        self.assertEqual(rows[305]["remaining_odd_tail_bound"], 11)

    def test_exact_rigid_weight_definition(self):
        from cst_small_seed_verify import zero_defect_correction
        for n in [16, 40, 93]:
            d = n + 1
            k = sigma(n)
            gap = (1 << k) - power3(d)
            q0 = zero_defect_correction(n)
            limit = gap * power3(d)
            rigid = rigid_consumed_weight(n)
            self.assertLess(power3(rigid) * q0, limit)
            if rigid + 1 <= d:
                self.assertGreaterEqual(power3(rigid + 1) * q0, limit)

    def test_rigid_and_polarization_tails_agree_on_stress_layers(self):
        for n in [16, 40, 93, 146, 199, 252, 305]:
            row = tail_localization(n)
            self.assertEqual(
                row["remaining_odd_tail_bound"],
                row["rigid_remaining_odd_tail_bound"],
            )


if __name__ == "__main__":
    unittest.main()
