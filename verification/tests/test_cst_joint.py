import unittest

from cst_joint import (
    activation_congruence,
    carry_step,
    enumerate_joint_orbits,
    joint_step,
    terminal_power_tail_return,
    zero_sum_tail_initial_digit_parity,
)
from cst_wrap import margin_wrap_step


class JointAutomatonTests(unittest.TestCase):
    def test_carry_step_inverts_digit_relation(self):
        self.assertEqual(carry_step(0, 1, 2), 1)
        self.assertEqual(carry_step(2, 0, 0), 1)

    def test_joint_step_matches_margin_recurrence(self):
        c, z = joint_step(0, 2, 1, 2, 10, 6)
        self.assertEqual(c, 1)
        self.assertEqual(z, margin_wrap_step(2, 1, 2, 10, 6))

    def test_joint_enumerator_is_exact_and_bounded(self):
        rows = enumerate_joint_orbits((1, 0), 0, 0, 3, 1, final_carry=0)
        self.assertTrue(rows)
        self.assertTrue(all(row["final_carry"] == 0 for row in rows))
        self.assertTrue(all(len(row["digits"]) == 2 for row in rows))

    def test_terminal_power_tail_return_law(self):
        self.assertIsNone(terminal_power_tail_return(2, 1))
        self.assertEqual(terminal_power_tail_return(4, 1), -3)
        self.assertEqual(terminal_power_tail_return(8, 2), -3)

    def test_activation_congruence_matches_power_tail_law(self):
        self.assertEqual(activation_congruence((1, 0), (2, -1), 5), (4, 0))
        self.assertEqual(activation_congruence((1, 0, 0), (2, -1, 0), 13), (8, 0))

    def test_zero_sum_tail_initial_digit_parity_law(self):
        self.assertTrue(zero_sum_tail_initial_digit_parity((1, 0), (2, -1)))
        self.assertTrue(zero_sum_tail_initial_digit_parity((1, 0), (0, 0)))
        self.assertFalse(zero_sum_tail_initial_digit_parity((1, 0), (-1, 0)))


if __name__ == "__main__":
    unittest.main()
