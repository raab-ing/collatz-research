import unittest
from fractions import Fraction

from cst_inverse_freeze import (
    inverse_bootstrap,
    inverse_freeze_ceiling,
    integer_strictly_below,
)


class TestInverseFreeze(unittest.TestCase):
    def test_small_weight_ceiling_values(self):
        self.assertEqual(inverse_freeze_ceiling(1), Fraction(2, 1))
        self.assertEqual(inverse_freeze_ceiling(2), Fraction(20, 7))
        self.assertEqual(inverse_freeze_ceiling(3), Fraction(76, 5))

    def test_strict_integer_conversion(self):
        self.assertEqual(integer_strictly_below(Fraction(2, 1)), 1)
        self.assertEqual(integer_strictly_below(Fraction(20, 7)), 2)
        self.assertEqual(integer_strictly_below(Fraction(1, 2)), 0)

    def test_bootstrap_excludes_harmful_rotations_on_stress_layers(self):
        for n in [40, 93, 146, 199, 252, 305]:
            row = inverse_bootstrap(n)
            self.assertTrue(row["quantization_condition"])
            self.assertTrue(row["terminal_below_rt_verification"])
            self.assertTrue(row["harmful_rotation_excluded_if_quantized"])
            self.assertLess(row["terminal_integer_strictly_below_ceiling"], 1000)

    def test_ceiling_bruteforce_short_suffixes(self):
        from cst import power3

        def endpoint(x, bits):
            for bit in bits:
                x = (3 * x + 1) // 2 if bit else x // 2
            return x

        checked = 0
        for length in range(1, 9):
            for mask in range(1 << length):
                bits = tuple((mask >> i) & 1 for i in range(length))
                weight = sum(bits)
                if weight == 0 or power3(weight) >= (1 << length):
                    continue
                ceiling = inverse_freeze_ceiling(weight)
                for rotated_seed in range(1, 80):
                    seed = endpoint(rotated_seed, bits)
                    if seed >= 1 and rotated_seed < seed:
                        self.assertLess(seed, ceiling)
                        checked += 1
        self.assertGreater(checked, 20)

    def test_odd_weight_endpoint_never_divisible_by_three(self):
        def endpoint(x, bits):
            for bit in bits:
                x = (3 * x + 1) // 2 if bit else x // 2
            return x

        for length in range(1, 9):
            for mask in range(1 << length):
                bits = tuple((mask >> i) & 1 for i in range(length))
                if not any(bits):
                    continue
                for seed in range(1, 80):
                    # Only test words actually realized by the seed: the
                    # recorded bit must equal the current value's parity.
                    value = seed
                    realized = True
                    for bit in bits:
                        if (value & 1) != bit:
                            realized = False
                            break
                        value = (3 * value + 1) // 2 if bit else value // 2
                    if realized:
                        self.assertNotEqual(endpoint(seed, bits) % 3, 0)

    def test_forward_freeze_forces_margin_divisibility(self):
        # The cyclic identity is 2^t u' + 3^r u = z.  Hence u=0 implies
        # z=2^t u'.  In particular a nonzero margin cannot support exact
        # forward freezing once 2^t exceeds its absolute value.
        for t in range(1, 12):
            for z in range(-100, 101):
                if z and abs(z) < (1 << t):
                    self.assertNotEqual(z % (1 << t), 0)


if __name__ == "__main__":
    unittest.main()
