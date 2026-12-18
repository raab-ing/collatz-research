import unittest
from fractions import Fraction

from cst import iter_admissible_positions, solution_for_positions, sigma, power3
from cst_dynamics import forward_iterates_memory


class TestDynamics(unittest.TestCase):
    def test_memory_affine_form_matches_direct_iteration(self):
        for n in range(2, 11):
            k = sigma(n)
            d = n + 1
            modulus = 1 << k
            inv = pow(power3(d) % modulus, -1, modulus)
            for positions, q in list(iter_admissible_positions(n))[:10]:
                sol = solution_for_positions(n, positions, q, inv)
                pos = set(positions)
                bits = tuple(int(i in pos) for i in range(k))
                rows = forward_iterates_memory(bits, sol.x)
                v = sol.x
                self.assertEqual(rows[0][1], Fraction(v))
                for t in range(1, k + 1):
                    bit = bits[t - 1]
                    v = (3 * v + 1) // 2 if bit else v // 2
                    self.assertEqual(rows[t][1], Fraction(v), (n, positions, t))
                self.assertEqual(rows[-1][1], Fraction(sol.y))
                self.assertEqual(rows[-1][3], Fraction(q, power3(d)))

    def test_positive_prefix_iterates_exceed_seed(self):
        for n in range(2, 11):
            k = sigma(n)
            for positions, _q in list(iter_admissible_positions(n))[:10]:
                pos = set(positions)
                bits = tuple(int(i in pos) for i in range(k))
                # Any positive integer seed following this word has the same inequality.
                for row in forward_iterates_memory(bits, 1000)[1:-1]:
                    self.assertGreater(row[1], Fraction(1000))

    def test_memory_is_reciprocal_odd_endpoint_levels(self):
        # If an odd step is the i-th odd step at zero-based position alpha,
        # its endpoint level is 3^i/2^(alpha+1), whose reciprocal doubled is
        # exactly the positional memory term 2^alpha/3^i.
        for n in range(2, 10):
            k = sigma(n)
            for positions, q in list(iter_admissible_positions(n))[:8]:
                total = Fraction(0)
                for i, alpha in enumerate(positions, 1):
                    endpoint_level = Fraction(power3(i), 1 << (alpha + 1))
                    total += 1 / (2 * endpoint_level)
                self.assertEqual(total, Fraction(q, power3(n + 1)))


if __name__ == "__main__":
    unittest.main()
