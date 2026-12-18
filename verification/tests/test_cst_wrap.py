import unittest
from itertools import combinations

from cst import power3, sigma
from cst_necklace import bits_from_positions
from cst_wrap import correction_reference_orbit, centered_realizer_displacements, correction_reference_minimum_gaps, endpoint_wrap_digit, inverse_tail_wrap_sum, margin_residue, margin_wrap_step, partial_wrap_sum, positive_activation_impossible, terminal_zero_digit_stats, trailing_zero_run_stats, wrap_digits, wrap_margin_sum, wrap_ranges, zero_tail_carry_orbits
from cst_necklace import necklace_realizers
from cst_small_seed_verify import accelerated_seed_word
from cst_uplift import inverse_uplift_coefficient, uplift_rows


def positive_words(n):
    k = sigma(n)
    d = n + 1
    for positions in combinations(range(k - 1), d):
        bits = bits_from_positions(positions, k)
        weight = 0
        ok = True
        for i, bit in enumerate(bits[:-1], 1):
            weight += bit
            if power3(weight) < (1 << i):
                ok = False
                break
        if ok:
            yield bits


class TestWrapDigits(unittest.TestCase):
    def test_margin_identity_and_digit_ranges(self):
        tested = 0
        for n in (5, 8):
            for bits in positive_words(n):
                rows = necklace_realizers(bits)
                self.assertEqual(wrap_margin_sum(bits), rows[0].y - rows[0].x)
                summary = wrap_ranges(bits)
                self.assertFalse(summary["bad_even"])
                self.assertFalse(summary["bad_odd"])
                tested += 1
        self.assertGreater(tested, 100)

    def test_digits_change_realizer_by_half_modulus_steps(self):
        bits = (1, 1, 1, 1, 1, 1, 0, 0, 0, 0)
        self.assertEqual(wrap_digits(bits), (1, 0, 0, 1, 0, 1, 0, 0, 0, -1))
        self.assertEqual(wrap_margin_sum(bits), -165)

    def test_partial_sum_uplift_and_inverse_freeze(self):
        inverse_freezes = 0
        tested = 0
        for bits in positive_words(8):
            rows0 = necklace_realizers(bits)
            x = rows0[0].x
            margin = rows0[0].y - rows0[0].x
            weight = sum(bits)
            for row in uplift_rows(bits, x):
                remaining = weight - sum(bits[: row.cut])
                if remaining:
                    predicted = -partial_wrap_sum(bits, row.cut) // power3(remaining)
                    self.assertEqual(predicted, row.uplift_coefficient)
                    self.assertEqual(partial_wrap_sum(bits, row.cut) % power3(remaining), 0)
                up = inverse_uplift_coefficient(bits, x, row.cut)
                if up == 0:
                    inverse_freezes += 1
                    self.assertEqual(partial_wrap_sum(bits, row.cut), margin)
                    self.assertEqual(inverse_tail_wrap_sum(bits, row.cut), 0)
                tested += 1
        self.assertGreater(inverse_freezes, 20)
        self.assertGreater(tested, 100)

    def test_zero_tail_carry_orbits(self):
        # The simplest carry chain 2,-1 across the first two positions of tail 100.
        orbits = zero_tail_carry_orbits((1, 0, 0))
        digit_rows = {row["digits"] for row in orbits}
        self.assertIn((2, -1, 0), digit_rows)
        self.assertIn((0, 0, 0), digit_rows)
        for row in orbits:
            self.assertEqual(row["carries"][-1], 0)
            self.assertGreaterEqual(min(row["carries"]), 0)
        # Every inverse-freezing tail digit sequence found in layer 8 is one
        # of the finitely many carry orbits of its tail bit pattern.
        checked = 0
        for bits in positive_words(8):
            rows0 = necklace_realizers(bits)
            x = rows0[0].x
            digits_all = wrap_digits(bits)
            for row in uplift_rows(bits, x):
                if inverse_uplift_coefficient(bits, x, row.cut) == 0:
                    tail = bits[row.cut :]
                    tail_digits = digits_all[row.cut :]
                    self.assertIn(tail_digits, {z["digits"] for z in zero_tail_carry_orbits(tail)})
                    checked += 1
        self.assertGreater(checked, 20)

    def test_generated_carry_orbits_have_zero_weighted_sum(self):
        def tail_sum(bits, digits):
            weight = sum(bits)
            total = 0
            consumed = 0
            for i, bit in enumerate(bits):
                consumed += bit
                total += digits[i] * (1 << i) * power3(weight - consumed)
            return total

        rows = 0
        for bits in [
            (1, 0, 0),
            (1, 1, 0, 0),
            (1, 1, 1, 0, 0, 0),
            (0, 1, 0, 1, 0, 0),
            (1, 0, 1, 1, 0, 0, 0),
        ]:
            orbits = zero_tail_carry_orbits(bits)
            self.assertLessEqual(len(orbits), 1 << sum(bits))
            for row in orbits:
                self.assertEqual(tail_sum(bits, row["digits"]), 0)
                self.assertEqual(row["carries"][-1], 0)
                rows += 1
        self.assertGreater(rows, 5)

    def test_endpoint_margin_wrap_recurrence(self):
        tested = 0
        for bits in positive_words(8):
            rows = necklace_realizers(bits)
            digits = wrap_digits(bits)
            k = len(bits)
            weight = sum(bits)
            z = rows[0].x - rows[0].y
            for t, digit in enumerate(digits):
                znext = margin_wrap_step(z, bits[t], digit, k, weight)
                rownext = rows[(t + 1) % k]
                self.assertEqual(znext, rownext.x - rownext.y)
                self.assertEqual(endpoint_wrap_digit(bits, t), digit)
                self.assertEqual((z - digit) % 2, 0)
                z = znext
                tested += 1
        self.assertGreater(tested, 100)

    def test_correction_reference_orbit(self):
        tested = 0
        for bits in positive_words(8):
            orbit = correction_reference_orbit(bits)
            for t, value in enumerate(orbit):
                if bits[t]:
                    nxt = (3 * value + 1) / 2
                else:
                    nxt = value / 2
                self.assertEqual(nxt, orbit[(t + 1) % len(bits)])
                tested += 1
        self.assertGreater(tested, 100)

    def test_necklace_minimal_initial_activation_law(self):
        tested = 0
        for bits in positive_words(8):
            rows = necklace_realizers(bits)
            if rows[0].x != min(row.x for row in rows):
                continue
            digit = wrap_digits(bits)[0]
            z0 = rows[0].x - rows[0].y
            self.assertLessEqual(digit, 0)
            self.assertEqual(digit, 0 if z0 % 2 == 0 else -1)
            tested += 1
        self.assertGreater(tested, 10)

    def test_high_champion_valuation_activation_law(self):
        tested = 0
        for n, x in [
            (40, 4591),
            (93, 432923),
            (146, 28290175),
            (199, 371871359),
            (252, 6250517663),
            (305, 33980539439),
        ]:
            length = sigma(n)
            self.assertTrue(positive_activation_impossible(length, x))
            bits = bits_from_positions(accelerated_seed_word(x, length).positions, length)
            rows = necklace_realizers(bits)
            digits = wrap_digits(bits)
            z = rows[0].x - rows[0].y
            valuation = (abs(z) & -abs(z)).bit_length() - 1
            first = next(i for i, digit in enumerate(digits) if digit)
            self.assertEqual(digits[first], -1)
            self.assertEqual(first, valuation)
            tested += 1
        self.assertEqual(tested, 6)

    def test_terminal_zero_digit_margin_divisibility(self):
        tested = 0
        for bits in positive_words(8):
            stats = terminal_zero_digit_stats(bits)
            if stats["last_nonzero"] is None:
                continue
            rows = necklace_realizers(bits)
            z0 = rows[0].x - rows[0].y
            r = stats["tail_odd_weight"]
            self.assertEqual(z0 % power3(r), 0)
            self.assertGreaterEqual(stats["tail_length"], r)
            tested += 1
        self.assertGreater(tested, 20)

    def test_modular_margin_geometric_progression(self):
        tested = 0
        for bits in positive_words(8):
            rows = necklace_realizers(bits)
            k = len(bits)
            weight = sum(bits)
            z0 = rows[0].x - rows[0].y
            odd_before = 0
            for t, row in enumerate(rows):
                residue = margin_residue(z0, k, weight, odd_before, t)
                self.assertEqual((row.x - row.y - residue) % ((1 << k) - power3(weight)), 0)
                odd_before += bits[t]
                tested += 1
        self.assertGreater(tested, 100)

    def test_trailing_zero_run_jump_bound(self):
        checked = 0
        for bits in positive_words(8):
            stats = trailing_zero_run_stats(bits)
            j = stats["last_nonzero_zero_run_position"]
            if j is None:
                continue
            rows = necklace_realizers(bits)
            self.assertGreater(rows[0].x, 1 << j)
            checked += 1
        # High champions have no nonzero wrap digit inside their trailing zero runs.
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
            stats = trailing_zero_run_stats(bits)
            self.assertIsNone(stats["last_nonzero_zero_run_position"])
            checked += 1
        self.assertGreater(checked, 5)

    def test_terminal_mod3_selection_law(self):
        compatible = 0
        for bits in positive_words(8):
            stats = trailing_zero_run_stats(bits)
            if stats["last_nonzero_zero_run_position"] is not None:
                continue
            rows = necklace_realizers(bits)
            if rows[0].x % 3 != rows[0].y % 3:
                continue
            final_odd = stats["last_odd"]
            digit = wrap_digits(bits)[final_odd]
            self.assertEqual(digit, 0)
            self.assertEqual((digit == 0), ((rows[0].y - rows[0].x) % 3 == 0))
            compatible += 1
        self.assertGreater(compatible, 5)

    def test_terminal_digit_is_margin_mod3_detector(self):
        tested = 0
        for bits in positive_words(8):
            stats = trailing_zero_run_stats(bits)
            if stats["last_nonzero_zero_run_position"] is not None:
                continue
            rows = necklace_realizers(bits)
            digit = wrap_digits(bits)[stats["last_odd"]]
            divisible = (rows[0].y - rows[0].x) % 3 == 0
            self.assertEqual(digit == 0, divisible)
            terminal = terminal_zero_digit_stats(bits)
            if divisible:
                self.assertEqual(digit, 0)
            else:
                self.assertIn(digit, (-1, 1, 2))
                self.assertEqual(terminal["last_nonzero"], stats["last_odd"])
                self.assertEqual(terminal["tail_odd_weight"], 0)
            tested += 1
        self.assertGreater(tested, 20)


    def test_fractional_carry_orbit_obeys_dual_recurrence(self):
        from fractions import Fraction
        from cst_wrap import fractional_carry_orbit, margin_wrap_step

        bits = (1, 0, 1, 1, 0, 0)
        digits = wrap_digits(bits)
        orbit = fractional_carry_orbit(bits)
        gap = Fraction((1 << len(bits)) - power3(sum(bits)))
        for t, bit in enumerate(bits):
            zt = int(orbit[t] * gap)
            zn = int(orbit[(t + 1) % len(bits)] * gap)
            self.assertEqual(margin_wrap_step(zt, bit, digits[t], len(bits), sum(bits)), zn)



    def test_universal_upper_margin_bound(self):
        tested = 0
        for bits in positive_words(8):
            rows = necklace_realizers(bits)
            gap = (1 << len(bits)) - power3(sum(bits))
            for row in rows:
                self.assertLess(row.x - row.y, gap)
                tested += 1
        self.assertGreater(tested, 100)



    def test_centered_realizer_displacement_identity(self):
        from fractions import Fraction

        tested = 0
        for bits in positive_words(8):
            rows = necklace_realizers(bits)
            refs = correction_reference_orbit(bits)
            displacement = centered_realizer_displacements(bits)
            gap = (1 << len(bits)) - power3(sum(bits))
            modulus = 1 << len(bits)
            for row, ref, u in zip(rows, refs, displacement):
                self.assertEqual(u, row.x - ref)
                self.assertEqual(Fraction(row.x - row.y, gap), u / modulus)
                tested += 1
        self.assertGreater(tested, 100)



    def test_correction_reference_orbit_has_strict_initial_minimum(self):
        tested = 0
        for bits in positive_words(8):
            gaps = correction_reference_minimum_gaps(bits)
            self.assertEqual(gaps[0], 0)
            self.assertTrue(all(gap > 0 for gap in gaps[1:]))
            tested += 1
        self.assertGreater(tested, 20)



if __name__ == "__main__":
    unittest.main()
