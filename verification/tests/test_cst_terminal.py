import unittest

from cst_necklace import bits_from_positions
from cst_small_seed_verify import accelerated_seed_word
from cst import sigma
from cst_terminal import terminal_branch_report


class TestTerminalBranch(unittest.TestCase):
    def test_high_champion_reports(self):
        rows = []
        for n, x in [
            (40, 4591),
            (93, 432923),
            (146, 28290175),
            (199, 371871359),
            (252, 6250517663),
            (305, 33980539439),
        ]:
            length = sigma(n)
            bits = bits_from_positions(accelerated_seed_word(x, length).positions, length)
            report = terminal_branch_report(bits)
            self.assertTrue(report["exact_zero_run"])
            self.assertTrue(report["exact_doubling"])
            self.assertTrue(report["digit_zero_iff_gap_divisible_by_3"])
            if report["final_odd_digit"] in (1, 2):
                self.assertTrue(report["terminal_formula"]["matches"])
            rows.append(report)
        self.assertEqual(len(rows), 6)
        self.assertIn("exact-inverse", {r["branch"] for r in rows})
        self.assertIn("isolated-modular", {r["branch"] for r in rows})


if __name__ == "__main__":
    unittest.main()
