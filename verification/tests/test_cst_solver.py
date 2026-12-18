import unittest

from cst_lattice import iter_first_crossing_words
from cst_solver import direct_endpoint_margin, scalar_witness_data, search_layer_witness, search_nondescender_witness


class SolverWitnessTests(unittest.TestCase):
    def test_small_first_crossing_words_have_no_nondescender(self):
        # Exhaustive independent SMT check through length 5.  These lengths
        # include the small non-separation-certified exceptional layers.
        for length in range(1, 6):
            for bits in iter_first_crossing_words(length):
                row = search_nondescender_witness(bits, timeout_ms=1000)
                self.assertEqual(row.status, "unsat", (length, bits, row))

    def test_direct_endpoint_margin(self):
        # 5 follows bits 1,0,0 toward descent 8,4,2.
        endpoint, margin = direct_endpoint_margin((1, 0, 0), 5)
        self.assertEqual(endpoint, 2)
        self.assertEqual(margin, -3)


    def test_scalar_reduction_matches_smt(self):
        # Apart from the excluded trivial 1-2 cycle, the exact scalar bound
        # agrees with independent z3 optimization on short lattice words.
        for bits in iter_first_crossing_words(4):
            row = scalar_witness_data(bits)
            smt = search_nondescender_witness(bits, timeout_ms=1000)
            self.assertEqual(row["endpoint_non_descent"], smt.status == "sat")
            if smt.status == "sat":
                self.assertEqual(smt.minimum_x, row["least_realizer"])



    def test_layer_wide_boolean_system_small_layers(self):
        for length in (1, 2, 4, 5, 7, 8):
            row = search_layer_witness(length, timeout_ms=1000)
            self.assertEqual(row["status"], "unsat", (length, row))



if __name__ == "__main__":
    unittest.main()
