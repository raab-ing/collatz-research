import unittest
from fractions import Fraction

from cst import iter_admissible_positions, power3, sigma, solution_for_positions
from cst_placement import (
    affine_orbit_values,
    compressed_run_factor,
    individual_floor_product_ceiling,
    placement_floors,
    packing_summary,
    positions_to_bits,
    reciprocal_product,
    run_compressed_product,
)


class TestPlacement(unittest.TestCase):
    def test_compressed_run_factor_examples(self):
        self.assertEqual(compressed_run_factor(1, 3), Fraction(10, 9))
        self.assertEqual(compressed_run_factor(2, 3), Fraction(32, 27))
        self.assertEqual(compressed_run_factor(3, 7), Fraction(208, 189))

    def test_run_compression_matches_reciprocal_product_for_complete_words(self):
        # Use actual orbit parities, ending at a zero so every visible run is complete.
        for seed, length in ((3, 5), (11, 5), (7, 6), (27, 9)):
            values = affine_orbit_values(seed, length)
            bits = tuple(value & 1 for value in values[:length])
            self.assertEqual(bits[-1], 0)
            self.assertEqual(
                reciprocal_product(bits, values),
                run_compressed_product(bits, values),
            )

    def test_canonical_correction_identity_through_layer_five(self):
        for n in range(1, 6):
            k = sigma(n)
            modulus = 1 << k
            inverse = pow(power3(n + 1) % modulus, -1, modulus)
            for positions, correction in iter_admissible_positions(n):
                solution = solution_for_positions(n, positions, correction, inverse)
                bits = positions_to_bits(positions, k)
                values = affine_orbit_values(solution.x, k)
                product = reciprocal_product(bits, values)
                self.assertEqual(solution.x * (product - 1), Fraction(correction, power3(n + 1)))

    def test_crt_floors_are_class_members_and_respect_actual_orbit(self):
        values = affine_orbit_values(27, 9)
        bits = tuple(value & 1 for value in values[:9])
        self.assertEqual(bits, (1, 1, 0, 1, 1, 1, 1, 1, 0))
        floors = placement_floors(bits, values, 2, 1)
        self.assertTrue(floors)
        for floor in floors:
            self.assertEqual((floor.floor - floor.residue) % floor.stride, 0)
            self.assertGreater(floor.floor, 1)
            self.assertEqual(floor.actual % floor.stride, floor.residue)


    def test_stress_candidates_are_first_term_packings_at_depth_eight(self):
        for seed, length in ((47, 54), (63, 54), (27, 59)):
            values = affine_orbit_values(seed, length)
            bits = tuple(value & 1 for value in values[:length])
            summary = packing_summary(bits, values, 8, seed)
            self.assertEqual(summary["total_lift"], 0)
            self.assertEqual(summary["zero_lift_count"], summary["run_count"])

    def test_individual_ceiling_is_positive_fraction(self):
        bits = positions_to_bits((0, 1, 3, 4), 8)
        ceiling = individual_floor_product_ceiling(bits, 2, 10)
        self.assertGreater(ceiling, 1)
        self.assertIsInstance(ceiling, Fraction)


if __name__ == "__main__":
    unittest.main()
