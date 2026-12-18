import unittest
from fractions import Fraction

from cst_lattice import iter_first_crossing_words
from cst_necklace import necklace_realizers
from cst_uplift_small_scan import scan_positive_uplifts_below
from cst_variable_renewal import fixed_target_renewal_audit
from cst_renewal import endpoint_excess_renewal_decrement, exact_margin_congruence, exact_margin_transform, exact_renewal_decrement, endpoint_residue, exact_collision_congruence, exact_collision_inverse_seed, exact_110_repetition_depth, exact_110_repetition_seed, completion_realizer_data, max_repeated_110_by_gap, repeated_110_gap, repeated_exact_collision_adic_residue, repeated_exact_collision_congruence, repeated_exact_collision_realizer_floor, correction_from_positions, decode_correction_positions, renewal_fractional_lattice_data, repeated_110_centered_pair, repeated_110_centered_state, uplift_renewal_center, repeated_exact_collision_integer_seed, positive_lift_data, repeated_exact_collision_transform, renewal_transform, split_renewal_data


def word_data(text):
    bits = tuple(map(int, text))
    r = necklace_realizers(bits)[0]
    power = 3 ** sum(bits)
    D = (1 << len(bits)) - power
    return r, Fraction(r.q, power), Fraction(D, power)


class TestRenewal(unittest.TestCase):
    def test_repeated_110_exact_renormalization(self):
        lift = positive_lift_data((1, 1, 0))
        self.assertEqual(lift["coefficient"], Fraction(9, 8))
        self.assertEqual(lift["memory"], Fraction(5, 9))

        r21, m21, d21 = word_data("111111001111000101010")
        r24, m24, d24 = word_data("110111111001111000101010")
        r27, m27, d27 = word_data("110110111111001111000101010")

        step = renewal_transform(lift["coefficient"], lift["memory"], m21, d21)
        self.assertEqual(step["memory"], m24)
        self.assertEqual(step["gap"], d24)
        self.assertEqual(
            exact_collision_inverse_seed(r21.x, lift["coefficient"], lift["memory"]),
            r24.x,
        )

        step = renewal_transform(lift["coefficient"], lift["memory"], m24, d24)
        self.assertEqual(step["memory"], m27)
        self.assertEqual(step["gap"], d27)
        self.assertEqual(
            exact_collision_inverse_seed(r24.x, lift["coefficient"], lift["memory"]),
            r27.x,
        )

    def test_exact_collision_ternary_congruence(self):
        lift = (1, 1, 0)
        self.assertTrue(exact_collision_congruence(lift, 319)["congruent"])
        self.assertTrue(exact_collision_congruence(lift, 283)["congruent"])
        self.assertFalse(exact_collision_congruence(lift, 251)["congruent"])

    def test_small_scale_avoids_exact_hit(self):
        # Exhaustively checked minimum endpoint residue at the (19,12) scale.
        prefix = tuple(map(int, "1111011111000101010"))
        self.assertEqual(endpoint_residue(prefix), 244)

    def test_universal_split_renewal_alternative(self):
        checked = 0
        for length in (5, 7, 10, 12, 13, 15):
            for bits in iter_first_crossing_words(length):
                for cut in range(1, length):
                    data = split_renewal_data(bits, cut)
                    self.assertTrue(data["alternative_holds"])
                    self.assertTrue(data["formula_matches"])
                    self.assertGreaterEqual(data["wrap_quotient"], 0)
                    checked += 1
        self.assertGreater(checked, 1000)

    def test_repeated_110_is_9_adic(self):
        self.assertEqual(exact_110_repetition_depth(319), 2)
        self.assertEqual(exact_110_repetition_seed(319, 1), 283)
        self.assertEqual(exact_110_repetition_seed(319, 2), 251)
        with self.assertRaises(ValueError):
            exact_110_repetition_seed(319, 3)
        lift = (1, 1, 0)
        self.assertEqual(repeated_exact_collision_transform(lift, 319, 2), 251)

    def test_repeated_collision_congruence(self):
        lift = (1, 1, 0)
        one = repeated_exact_collision_congruence(lift, 1)
        two = repeated_exact_collision_congruence(lift, 2)
        self.assertEqual((one["modulus"], one["residue"]), (9, 4))
        self.assertEqual((two["modulus"], two["residue"]), (81, 76))
        self.assertEqual(repeated_exact_collision_integer_seed(lift, 319, 1), 283)
        self.assertEqual(repeated_exact_collision_integer_seed(lift, 319, 2), 251)
        self.assertIsNone(repeated_exact_collision_integer_seed(lift, 319, 3))

    def test_small_uplift_realizer_scan_anchor(self):
        hits19 = scan_positive_uplifts_below(19, 12, 251)
        self.assertEqual(len(hits19), 1)
        self.assertEqual(hits19[0]["seed"], 239)
        self.assertEqual(hits19[0]["bits"], "1111011111000101010")
        self.assertEqual(scan_positive_uplifts_below(38, 24, 251), [])

    def test_repeated_110_gap_clock(self):
        # The length-21 chain base has length 21 and odd weight 13.
        delta = Fraction((1 << 21) - 3 ** 13, 3 ** 13)
        self.assertEqual(max_repeated_110_by_gap(delta), 2)
        self.assertGreater(repeated_110_gap(delta, 2), 0)
        self.assertLess(repeated_110_gap(delta, 3), 0)
        # Even the sharpest possible first-crossing gap delta<1 permits at most five.
        self.assertLessEqual(max_repeated_110_by_gap(Fraction(999999, 1000000)), 5)

    def test_variable_uplift_exclusion_certificate_anchor(self):
        hits = scan_positive_uplifts_below(19, 12, 251)
        self.assertEqual([(h["seed"], h["endpoint"]) for h in hits], [(239, 244)])
        for scale in ((38, 24), (84, 53), (103, 65)):
            self.assertEqual(scan_positive_uplifts_below(*scale, 251), [])

    def test_completion_realizer_parity_rule(self):
        low = completion_realizer_data(tuple(map(int, "1111011111000101010")))
        self.assertEqual((low["prefix_realizer"], low["prefix_endpoint"], low["epsilon"]), (239, 244, 0))
        self.assertEqual(low["completion_realizer"], 239)
        self.assertEqual(low["completion_endpoint"], 122)
        odd = completion_realizer_data(tuple(map(int, "1111110011110001010")))
        self.assertEqual((odd["prefix_realizer"], odd["prefix_endpoint"], odd["epsilon"]), (319, 325, 1))
        self.assertEqual(odd["completion_realizer"], 319 + 2 ** 19)
        self.assertEqual(odd["completion_endpoint"], (325 + 3 ** 12) // 2)

    def test_completion_rule_cross_validates_word_realizer(self):
        from cst_concat import word_realizer
        for text in ("1111011111000101010", "1111110011110001010", "110"):
            prefix = tuple(map(int, text))
            data = completion_realizer_data(prefix)
            completed = word_realizer(prefix + (0,))
            self.assertEqual(data["completion_realizer"], completed.x)
            self.assertEqual(data["completion_endpoint"], completed.y)

    def test_fixed_target_251_renewal_audit(self):
        slack = Fraction(1 << 27, 3 ** 17)
        audit = fixed_target_renewal_audit(251, slack)
        self.assertEqual(audit["max_positive_prefix_length"], 58)
        self.assertEqual(len(audit["positive_uplift_prefixes"]), 1)
        row = audit["positive_uplift_prefixes"][0]
        self.assertEqual((row["seed"], row["uplift_length"], row["endpoint"]), (239, 19, 244))
        self.assertFalse(audit["exact_regeneration_possible"])
        unfiltered = fixed_target_renewal_audit(251)
        self.assertTrue(unfiltered["exact_regeneration_possible"])

    def test_exact_renewal_preserves_endpoint(self):
        endpoints = []
        margins = []
        for text in ("111111001111000101010", "110111111001111000101010", "110110111111001111000101010"):
            r = necklace_realizers(tuple(map(int, text)))[0]
            endpoints.append(r.y)
            margins.append(r.x - r.y)
        self.assertEqual(endpoints, [244, 244, 244])
        self.assertEqual(margins, [75, 39, 7])
        # For fixed endpoint 244, one 110 uplift maps margin G to (8G-249)/9.
        self.assertEqual((8 * 75 - 249) // 9, 39)
        self.assertEqual((8 * 39 - 249) // 9, 7)
        self.assertLess(8 * 7 - 249, 0)

    def test_endpoint_excess_decrement_law(self):
        from cst_necklace import necklace_realizers
        from cst_semigroup import normalized_endpoint_data

        texts = ("111111001111000101010", "110111111001111000101010")
        rows = []
        for text in texts:
            bits = tuple(map(int, text))
            r = necklace_realizers(bits)[0]
            rows.append(normalized_endpoint_data(len(bits), sum(bits), r.x, r.y, r.q))
        suffix, parent = rows
        dec = endpoint_excess_renewal_decrement(
            Fraction(9, 8),
            Fraction(5, 9),
            suffix["memory"],
            suffix["relative_gap"],
        )
        self.assertEqual(dec, suffix["endpoint_excess"] - parent["endpoint_excess"])
        self.assertGreater(dec, 0)

    def test_variable_exact_margin_transform(self):
        self.assertEqual(exact_margin_transform(Fraction(9, 8), Fraction(5, 9), 244, 75), 39)
        self.assertEqual(exact_margin_transform(Fraction(9, 8), Fraction(5, 9), 244, 39), 7)
        self.assertLess(exact_margin_transform(Fraction(9, 8), Fraction(5, 9), 244, 7), 0)
        # Hitting the fixed endpoint itself (zero target margin) always crosses negative.
        self.assertLess(exact_margin_transform(Fraction(9, 8), Fraction(5, 9), 244, 0), 0)

    def test_endpoint_shadow_margin_congruence(self):
        strip = tuple(map(int, "1111011111000101010"))
        z = exact_margin_congruence(strip, 244, 7)
        self.assertTrue(z["endpoint_shadow"])
        self.assertTrue(z["shadow_excludes_margin"])
        self.assertFalse(z["congruent"])
        self.assertEqual(z["modulus"], 531441)

    def test_repeated_collision_stable_adic_residue(self):
        for reps in (1, 2, 3, 5):
            z = repeated_exact_collision_adic_residue((1, 1, 0), reps)
            old = repeated_exact_collision_congruence((1, 1, 0), reps)
            self.assertEqual(z["residue"], old["residue"])
            self.assertEqual(z["residue"], 9 ** reps - 5)
        # The nested congruences are prefix-compatible reductions of one 3-adic integer.
        z2 = repeated_exact_collision_adic_residue((1, 1, 0), 3)
        z1 = repeated_exact_collision_adic_residue((1, 1, 0), 1)
        self.assertEqual(z2["least_residue_zero_based"] % 9, z1["least_residue_zero_based"])

    def test_uplift_renewal_center_homothety(self):
        for bits in ((1, 1, 0), tuple(map(int, "1111011111000101010"))):
            lift = positive_lift_data(bits)
            center = uplift_renewal_center(bits)
            C = lift["coefficient"]
            if bits == (1, 1, 0):
                self.assertEqual(center, -5)
            for target in (251, 1000):
                inv = exact_collision_inverse_seed(target, C, lift["memory"])
                self.assertEqual(inv - center, (Fraction(target) - center) / C)
            # Margin cost is c times endpoint distance from the same center.
            endpoint = 244
            margin_cost = (C - 1) * endpoint + C * lift["memory"]
            self.assertEqual(margin_cost, (C - 1) * (endpoint - center))

    def test_repeated_exact_collision_realizer_floor(self):
        for reps in (1, 2, 3, 5):
            floor = repeated_exact_collision_realizer_floor((1, 1, 0), reps)
            self.assertEqual(floor, 9 ** reps - 5)
            residue = repeated_exact_collision_congruence((1, 1, 0), reps)["residue"]
            self.assertGreaterEqual(residue, floor)
        strip = tuple(map(int, "1111011111000101010"))
        for reps in range(1, 5):
            floor = repeated_exact_collision_realizer_floor(strip, reps)
            residue = repeated_exact_collision_congruence(strip, reps)["residue"]
            self.assertGreaterEqual(Fraction(residue), floor)

    def test_endpoint_residue_is_center_congruence(self):
        for text in ("110", "1111011111000101010"):
            bits = tuple(map(int, text))
            center = uplift_renewal_center(bits)
            weight = sum(bits)
            modulus = 3 ** weight
            centered = center.numerator * pow(center.denominator, -1, modulus) % modulus
            self.assertEqual(centered or modulus, endpoint_residue(bits))

    def test_exact_renewal_decrement_is_inverse_seed_difference(self):
        lift = positive_lift_data((1, 1, 0))
        for target, seed in ((319, 283), (283, 251)):
            z = exact_renewal_decrement((1, 1, 0), target)
            self.assertTrue(z["divisible"])
            self.assertEqual(z["inverse_seed"], seed)
            self.assertEqual(z["decrement"], target - seed)
            self.assertEqual(Fraction(seed), exact_collision_inverse_seed(target, lift["coefficient"], lift["memory"]))
        miss = exact_renewal_decrement((1, 1, 0), 251)
        self.assertFalse(miss["divisible"])

    def test_repeated_110_centered_pair_parametrization(self):
        self.assertEqual(repeated_110_centered_pair(4, 2), (319, 251))
        self.assertEqual(repeated_110_centered_pair(4, 6), (2125759, 1048571))

    def test_repeated_110_intermediate_centered_states(self):
        states = [repeated_110_centered_state(4, 2, j) for j in range(3)]
        self.assertEqual(states, [251, 283, 319])
        # Every positive even cofactor follows the pure repeated block pattern.
        for r in range(1, 5):
            for u in (2, 4, 10):
                x = repeated_110_centered_state(u, r, 0)
                bits = []
                for _ in range(3 * r):
                    bit = x & 1
                    bits.append(bit)
                    x = (3 * x + 1) // 2 if bit else x // 2
                self.assertEqual(bits, [1, 1, 0] * r)
                self.assertEqual(x, repeated_110_centered_state(u, r, r))

    def test_exceptional_chain_extends_through_subcritical_suffix(self):
        # The complete renewal graph must include suffixes that are not themselves
        # coefficient-positive first-crossing lattice words.
        base = tuple(map(int, "1111001111000101010"))
        words = [base]
        for uplift in ("11", "110", "110"):
            words.append(tuple(map(int, uplift)) + words[-1])
        data = [necklace_realizers(word)[0] for word in words]
        self.assertEqual([r.x for r in data], [719, 319, 283, 251])
        self.assertEqual([r.y for r in data], [244, 244, 244, 244])
        # The length-19 base is subcritical internally: its coefficient is already
        # below one, so it is invisible to the lattice-only renewal graph.
        self.assertLess(3 ** sum(base), 2 ** len(base))

    def test_exact_renewal_divisibility_implies_uplift_parity(self):
        # The endpoint divisibility condition is sufficient, not merely necessary:
        # reducing the exact affine equality modulo 2^l forces the inverse seed
        # into the unique parity class of the uplift word.
        prefixes = [(1,), (1, 1), (1, 1, 0), (1, 1, 1, 0), (1, 1, 0, 1),
                    tuple(map(int, "11110111000"))]
        for prefix in prefixes:
            for target in range(1, 180):
                hit = exact_renewal_decrement(prefix, target)
                if not hit["positive"]:
                    continue
                x = hit["inverse_seed"]
                bits = []
                for _ in prefix:
                    bit = x & 1
                    bits.append(bit)
                    x = (3 * x + 1) // 2 if bit else x // 2
                self.assertEqual(tuple(bits), prefix)
                self.assertEqual(x, target)

    def test_fractional_lattice_renewal_form(self):
        hit = renewal_fractional_lattice_data((1, 1, 0), 319)
        self.assertTrue(hit["exact"])
        self.assertEqual(hit["value"], 36)
        self.assertEqual(hit["decrement"], 36)
        miss = renewal_fractional_lattice_data(tuple(map(int, "1111011111000101010")), 251)
        self.assertFalse(miss["exact"])
        self.assertEqual(miss["value"].denominator, 531441)
        self.assertLess(miss["nearest_distance"], 1)

    def test_positional_correction_two_adic_decoding(self):
        for text in ("110", "11110111000", "1111011111000101010"):
            bits = tuple(map(int, text))
            positions = tuple(i for i, bit in enumerate(bits) if bit)
            q = correction_from_positions(positions)
            self.assertEqual(q, positive_lift_data(bits)["correction"])
            self.assertEqual(decode_correction_positions(sum(bits), q), positions)
        # Exhaustive injectivity check at the critical scale (19,12).
        seen = {}
        for mask in range(1 << 18):
            bits = (1,) + tuple((mask >> i) & 1 for i in range(18))
            if sum(bits) != 12:
                continue
            weight = 0
            positive = True
            for t, bit in enumerate(bits, 1):
                weight += bit
                if 3 ** weight <= 2 ** t:
                    positive = False
                    break
            if not positive:
                continue
            positions = tuple(i for i, bit in enumerate(bits) if bit)
            q = correction_from_positions(positions)
            self.assertNotIn(q, seen)
            seen[q] = positions
            self.assertEqual(decode_correction_positions(12, q), positions)

    def test_target_uplift_candidates_exact_small_scale(self):
        from cst_renewal import target_uplift_candidates

        hits244 = target_uplift_candidates(19, 12, 244)
        self.assertEqual(len(hits244), 1)
        self.assertEqual("".join(map(str, hits244[0]["bits"])), "1111011111000101010")
        self.assertEqual(hits244[0]["wrap_quotient"], 1)
        self.assertEqual(target_uplift_candidates(19, 12, 251), [])
        self.assertEqual(target_uplift_candidates(19, 12, 719), [])

        hits692 = target_uplift_candidates(38, 24, 692)
        self.assertEqual(len(hits692), 1)
        self.assertEqual(
            "".join(map(str, hits692[0]["bits"])),
            "11111011100101111001001111111101010000",
        )

    def test_fixed_target_exact_renewal_audit_congruence_hits(self):
        from fractions import Fraction
        from cst_renewal import fixed_target_exact_renewal_audit

        delta319 = Fraction((1 << 21) - 3**13, 3**13)
        audit = fixed_target_exact_renewal_audit(319, delta319, 20)
        self.assertEqual(
            [("".join(map(str, h["bits"])), h["inverse_seed"]) for h in audit["hits"]],
            [("110", Fraction(283)), ("110110", Fraction(251))],
        )

        delta251 = Fraction((1 << 27) - 3**17, 3**17)
        audit251 = fixed_target_exact_renewal_audit(251, delta251, 103)
        self.assertEqual(audit251["hits"], [])

    def test_scale_38_collision_channel_is_rigid(self):
        # Exhaustive scale-(38,24) scan found only translation-by-4 collision
        # pairs.  This pair is the first channel example in the artifact.
        masks = (20054514687, 93798628059)
        rows = []
        for mask in masks:
            bits = tuple((mask >> i) & 1 for i in range(38))
            positions = tuple(i for i, bit in enumerate(bits) if bit)
            q = correction_from_positions(positions)
            rows.append((bits, positions, q))
            self.assertEqual(endpoint_residue(bits), 12889491472)
        (bits_a, pos_a, q_a), (bits_b, pos_b, q_b) = rows
        self.assertEqual(q_b - q_a, 4 * 3 ** 24)
        first = next(i for i, (a, b) in enumerate(zip(pos_a, pos_b), 1) if a != b)
        self.assertEqual(first, 3)
        self.assertEqual(min(pos_a[first - 1], pos_b[first - 1]), 2)


if __name__ == "__main__":
    unittest.main()
