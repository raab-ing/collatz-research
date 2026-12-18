import unittest

from cst_necklace import necklace_realizers
from cst_variable_renewal import positive_prefix_until_failure


class PositivePrefixInverseFloorTests(unittest.TestCase):
    def test_extremal_survivors_are_exact_first_crossing_realizers(self):
        for seed, positive_length, length, weight in (
            (27, 58, 59, 37),
            (217740015, 394, 395, 249),
        ):
            data = positive_prefix_until_failure(seed)
            self.assertEqual(data["last_positive_length"], positive_length)
            bits = data["bits"][:length]
            self.assertEqual(len(bits), length)
            self.assertEqual(sum(bits), weight)
            value = seed
            word = []
            for _ in range(length):
                word.append(value & 1)
                value = (3 * value + 1) // 2 if value & 1 else value // 2
            self.assertEqual(bits, word)
            realizer = necklace_realizers(tuple(bits))[0]
            self.assertEqual(realizer.x, seed)
            self.assertEqual(realizer.y, value)
            self.assertLess(value, seed)

    def test_inverse_floor_logic_on_length395_champion(self):
        # The seed has positive proper prefixes through length 394 and then
        # crosses at length 395.  Hence its positive-prefix length is exactly
        # the quantity used in the inverse floor theorem.
        data = positive_prefix_until_failure(217740015)
        self.assertEqual(data["failure_length"], 395)
        self.assertEqual(sum(data["bits"]), 249)


if __name__ == "__main__":
    unittest.main()
