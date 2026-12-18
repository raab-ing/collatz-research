import json
import unittest

from cst_positive_paths import positive_prefix_counts


class PositiveSieveArtifactTests(unittest.TestCase):
    def test_first32_parity_bits_depend_only_on_modulo_2_32(self):
        modulus = 1 << 32

        def bits32(x):
            out = []
            for _ in range(32):
                out.append(x & 1)
                x = (3 * x + 1) // 2 if x & 1 else x // 2
            return out

        for residue in (1, 3, 5, 27, 703, 35655, 2**31 - 1):
            base = bits32(residue)
            for multiple in (1, 7, 123):
                self.assertEqual(bits32(residue + multiple * modulus), base)

    def test_length32_sieve_population_equals_exact_path_count(self):
        meta = json.load(open("data/cst-positive-sieve32.json"))
        expected = positive_prefix_counts(32)[-1]
        self.assertEqual(meta["population"], expected)
        self.assertEqual(meta["expected_positive_path_count_A32"], expected)
        self.assertEqual(meta["bytes"], 2**28)
        self.assertEqual(meta["m"], 32)


if __name__ == "__main__":
    unittest.main()
