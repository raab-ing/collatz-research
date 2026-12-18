import unittest

from cst_cellular import alternating_suffix_length, collapse_signature, binary_spacetime, initial_odd_run_length, odd_run_iterate_formula, run_transition_inverse_residue, compose_run_transitions, run_correction_decomposition, odd_run_transition, trailing_ones


class CellularBitwiseTests(unittest.TestCase):
    def test_alternating_suffix_equals_odd_collapse_signature(self):
        for x in range(1, 2000, 2):
            self.assertEqual(alternating_suffix_length(x), collapse_signature(x))

    def test_zero_run_after_odd_is_signature_minus_one(self):
        for x in (5, 21, 85, 341):
            rows = binary_spacetime(x, 14)
            signature = rows[0]["collapse_signature"]
            zeros = 0
            for row in rows[1:]:
                if row["parity"]:
                    break
                zeros += 1
            self.assertEqual(signature - 1, zeros)


    def test_trailing_ones_equals_initial_odd_run(self):
        for x in range(1, 2000, 2):
            self.assertEqual(trailing_ones(x), initial_odd_run_length(x))

    def test_initial_odd_run_closed_form(self):
        for x in range(1, 1000, 2):
            r = trailing_ones(x)
            rows = binary_spacetime(x, r)
            for j in range(r + 1):
                self.assertEqual(rows[j]["value"], odd_run_iterate_formula(x, j))



    def test_odd_run_transition_equation(self):
        for x in (7, 11, 27, 85, 341, 703):
            row = odd_run_transition(x)
            self.assertTrue(row["transition_holds"])
            self.assertEqual(row["transition_lhs"], row["transition_rhs"])



    def test_run_transition_inverse_residue(self):
        for x in (7, 11, 27, 85, 341, 703, 4591):
            row = odd_run_transition(x)
            residue, modulus = run_transition_inverse_residue(row["a"], row["z"], row["a_next"])
            self.assertEqual((row["U"] - residue) % modulus, 0)



    def test_compose_run_transitions(self):
        rows = []
        x = 4591
        for _ in range(4):
            row = odd_run_transition(x)
            rows.append(row)
            x = row["next_odd"]
        comp = compose_run_transitions(rows)
        self.assertEqual(comp["predicted_final_U"], rows[-1]["U_next"])



    def test_run_correction_decomposition_matches_necklace_q(self):
        from cst_lattice import iter_first_crossing_words
        from cst_necklace import necklace_realizers
        for bits in iter_first_crossing_words(8):
            row = necklace_realizers(bits)[0]
            comp = run_correction_decomposition(bits)
            self.assertEqual(comp["q"], row.q)



if __name__ == "__main__":
    unittest.main()
