import unittest

from cst import iter_admissible_positions, solution_for_positions, sigma, power3
from cst_rotation import full_cycle_charge_contraction_defect, correction_from_positions, one_step_rotation_q, rotate_positions_left, rotate_correction_step, rotation_endpoint_defect, rotation_memory_excess_transfer, rotation_affine_margin_defect


class TestRotationAlgebra(unittest.TestCase):
    def test_one_step_correction_formula(self):
        for n in range(2, 13):
            k = sigma(n)
            d = n + 1
            modulus = 1 << k
            inv = pow(power3(d) % modulus, -1, modulus)
            for positions, _q in list(iter_admissible_positions(n))[:20]:
                positions = tuple(positions)
                rot = rotate_positions_left(positions, k)
                direct = correction_from_positions(rot, d)
                self.assertEqual(direct, one_step_rotation_q(positions, k, d))

    def test_exact_endpoint_rotation_identity(self):
        for n in range(2, 13):
            k = sigma(n)
            d = n + 1
            modulus = 1 << k
            inv = pow(power3(d) % modulus, -1, modulus)
            for positions, q in list(iter_admissible_positions(n))[:20]:
                positions = tuple(positions)
                sol = solution_for_positions(n, positions, q, inv)
                rot = rotate_positions_left(positions, k)
                qrot = correction_from_positions(rot, d)
                xrot = (-inv * qrot) % modulus
                yrot = (power3(d) * xrot + qrot) // modulus
                tx = (3 * sol.x + 1) // 2
                lhs = power3(d) * (tx - xrot)
                rhs = (1 << (k - 1)) * (3 * sol.y + 1 - 2 * yrot)
                self.assertEqual(lhs, rhs)

    def test_positive_rotation_minimizes_correction_exhaustively(self):
        def positive(bits):
            return all(power3(sum(bits[:t])) >= (1 << t) for t in range(1, len(bits)))
        for n in [8, 10]:
            k = sigma(n)
            for positions, _q in iter_admissible_positions(n):
                positions = tuple(positions)
                bits = [int(i in positions) for i in range(k)]
                rows = []
                for r in range(k):
                    rb = bits[r:] + bits[:r]
                    rp = tuple(i for i, bit in enumerate(rb) if bit)
                    rows.append((correction_from_positions(rp, n + 1), positive(rb)))
                positive_rows = [q for q, ok in rows if ok]
                self.assertEqual(len(positive_rows), 1)
                self.assertEqual(positive_rows[0], min(q for q, _ok in rows))


    def test_unified_even_odd_rotation_identity(self):
        for n in [5, 8]:
            k = sigma(n)
            d = n + 1
            modulus = 1 << k
            inv = pow(power3(d) % modulus, -1, modulus)
            checked = 0
            for positions, _q in iter_admissible_positions(n):
                bits = [int(i in positions) for i in range(k)]
                for r in range(k):
                    rb = bits[r:] + bits[:r]
                    rp = tuple(i for i, bit in enumerate(rb) if bit)
                    q0 = correction_from_positions(rp, d)
                    x = (-inv * q0) % modulus
                    y = (power3(d) * x + q0) // modulus
                    sb = rb[1:] + rb[:1]
                    sp = tuple(i for i, bit in enumerate(sb) if bit)
                    q1 = correction_from_positions(sp, d)
                    xrot = (-inv * q1) % modulus
                    yrot = (power3(d) * xrot + q1) // modulus
                    self.assertEqual(
                        rotation_endpoint_defect(x, y, xrot, yrot, k, d, rb[0]),
                        0,
                    )
                    checked += 1
            self.assertGreater(checked, 0)

    def test_rotate_correction_step(self):
        for n in range(2, 11):
            k = sigma(n)
            for positions, q in list(iter_admissible_positions(n))[:20]:
                positions = tuple(positions)
                bits = [int(i in positions) for i in range(k)]
                rot = rotate_positions_left(positions, k)
                self.assertEqual(
                    correction_from_positions(rot, n + 1),
                    rotate_correction_step(q, bits[0], k, n + 1),
                )

    def test_rotation_intercept_is_half_descent_denominator(self):
        for n in range(2, 11):
            k = sigma(n)
            d = n + 1
            gap = (1 << k) - power3(d)
            for positions, q in list(iter_admissible_positions(n))[:10]:
                self.assertEqual(
                    rotate_correction_step(q, 1, k, d),
                    (3 * q + gap) // 2,
                )

    def test_rotation_memory_excess_transfer(self):
        from fractions import Fraction
        for n in [5, 8]:
            k = sigma(n)
            d = n + 1
            modulus = 1 << k
            inv = pow(power3(d) % modulus, -1, modulus)
            final_coefficient = Fraction(power3(d), modulus)
            for positions, q in list(iter_admissible_positions(n))[:8]:
                positions = tuple(positions)
                sol = solution_for_positions(n, positions, q, inv)
                bits = [int(i in positions) for i in range(k)]
                memory = Fraction(q, power3(d))
                forward = sol.x
                for t in range(1, k):
                    bit = bits[t - 1]
                    forward = (3 * forward + 1) // 2 if bit else forward // 2
                    weight_prefix = sum(bits[:t])
                    coefficient_prefix = Fraction(power3(weight_prefix), 1 << t)
                    rotated = bits[t:] + bits[:t]
                    rp = tuple(i for i, bit2 in enumerate(rotated) if bit2)
                    qrot = correction_from_positions(rp, d)
                    rotated_memory = Fraction(qrot, power3(d))
                    self.assertEqual(
                        rotation_memory_excess_transfer(
                            memory,
                            rotated_memory,
                            forward,
                            sol.x,
                            coefficient_prefix,
                            final_coefficient,
                        ),
                        0,
                    )

    def test_rotation_affine_margin_invariant(self):
        from fractions import Fraction
        for n in [5, 8]:
            k = sigma(n)
            d = n + 1
            gap = (1 << k) - power3(d)
            modulus = 1 << k
            inv = pow(power3(d) % modulus, -1, modulus)
            for positions, q in list(iter_admissible_positions(n))[:8]:
                positions = tuple(positions)
                sol = solution_for_positions(n, positions, q, inv)
                bits = [int(i in positions) for i in range(k)]
                forward = sol.x
                for t in range(1, k):
                    bit = bits[t - 1]
                    forward = (3 * forward + 1) // 2 if bit else forward // 2
                    coefficient_prefix = Fraction(power3(sum(bits[:t])), 1 << t)
                    rotated = bits[t:] + bits[:t]
                    rp = tuple(i for i, bit2 in enumerate(rotated) if bit2)
                    qrot = correction_from_positions(rp, d)
                    self.assertEqual(
                        rotation_affine_margin_defect(
                            gap,
                            forward,
                            qrot,
                            coefficient_prefix,
                            gap * sol.x - q,
                        ),
                        0,
                    )


    def test_full_cycle_charge_contraction(self):
        from cst_lattice import iter_first_crossing_words
        from cst_necklace import necklace_realizers
        for bits in iter_first_crossing_words(5):
            row = necklace_realizers(bits)[0]
            D = (1 << len(bits)) - 3**sum(bits)
            self.assertEqual(full_cycle_charge_contraction_defect(D, row.x, row.y, row.q, sum(bits), len(bits)), 0)



if __name__ == "__main__":
    unittest.main()
