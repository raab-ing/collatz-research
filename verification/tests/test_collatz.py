import unittest

from collatz import (
    accelerated_orbit,
    accelerated_step,
    _SieveState,
    _sieve_children,
    _step_nonnegative,
    adaptive_descent_sieve,
    affine_for_word,
    analyze_residue_class,
    coefficient_stopping_time,
    compare_stopping_times,
    find_cycle_fixed_points,
    first_descent_time,
    parity_word,
    standard_step,
    steps_to_trivial_cycle,
)


class TestBasicMaps(unittest.TestCase):
    def test_standard_collatz_step(self):
        self.assertEqual(standard_step(10), 5)
        self.assertEqual(standard_step(5), 16)

    def test_accelerated_examples(self):
        self.assertEqual(accelerated_step(10), 5)
        self.assertEqual(accelerated_step(5), 8)
        self.assertEqual(accelerated_orbit(10, 5), [10, 5, 8, 4, 2, 1])
        self.assertEqual(accelerated_orbit(11, 8), [11, 17, 26, 13, 20, 10, 5, 8, 4])

    def test_hitting_and_descent(self):
        self.assertEqual(steps_to_trivial_cycle(1), 0)
        self.assertEqual(steps_to_trivial_cycle(10), 4)
        self.assertEqual(first_descent_time(10), 1)
        self.assertEqual(first_descent_time(5), 2)

    def test_coefficient_stopping_time(self):
        self.assertEqual(coefficient_stopping_time(10), 1)
        self.assertEqual(coefficient_stopping_time(5), 2)
        self.assertLessEqual(coefficient_stopping_time(27), first_descent_time(27))
        self.assertEqual(compare_stopping_times(200), [])


class TestAffineCalculus(unittest.TestCase):
    def test_affine_recurrence_examples(self):
        self.assertEqual(affine_for_word((1,)).alpha, 3)
        self.assertEqual(affine_for_word((1,)).beta, 1)
        segment = affine_for_word((0, 1))
        self.assertEqual((segment.alpha, segment.beta, segment.denominator), (3, 2, 4))

    def test_affine_matches_bruteforce(self):
        for n in range(1, 500):
            for depth in range(1, 9):
                word = parity_word(n, depth)
                segment = affine_for_word(word)
                brute = n
                for _ in range(depth):
                    brute = accelerated_step(brute)
                self.assertEqual(segment.evaluate_exact(n), brute)

    def test_parity_words_are_unique_modulo_power_of_two(self):
        for depth in range(1, 9):
            words = {parity_word(residue, depth) for residue in range(1 << depth)}
            self.assertEqual(len(words), 1 << depth)


class TestResidueCertificates(unittest.TestCase):
    def test_even_numbers_descend(self):
        cert = analyze_residue_class(0, 1)
        self.assertTrue(cert.contracts)
        self.assertEqual(cert.descent_threshold, 1)
        self.assertEqual(tuple(cert.exception_members()), ())

    def test_one_mod_four_descends_with_only_exception_one(self):
        cert = analyze_residue_class(1, 2)
        self.assertTrue(cert.contracts)
        self.assertEqual(cert.word, (1, 0))
        self.assertEqual((cert.segment.alpha, cert.segment.beta), (3, 1))
        self.assertEqual(cert.descent_threshold, 2)
        self.assertEqual(tuple(cert.exception_members()), (1,))

    def test_three_mod_sixteen_descends_without_exceptions(self):
        cert = analyze_residue_class(3, 4)
        self.assertTrue(cert.contracts)
        self.assertEqual(cert.word, (1, 1, 0, 0))
        self.assertEqual((cert.segment.alpha, cert.segment.beta), (9, 5))
        self.assertEqual(cert.descent_threshold, 1)
        self.assertEqual(tuple(cert.exception_members()), ())

    def test_seven_mod_sixteen_is_not_linearly_contracting(self):
        cert = analyze_residue_class(7, 4)
        self.assertFalse(cert.contracts)
        self.assertIsNone(cert.descent_threshold)

    def test_cycle_fixed_point_search_finds_only_trivial_small_cycle(self):
        self.assertEqual(find_cycle_fixed_points(1), ())
        self.assertEqual(
            [candidate.value for candidate in find_cycle_fixed_points(2)],
            [1, 2],
        )
        for depth in range(3, 9):
            values = {candidate.value for candidate in find_cycle_fixed_points(depth)}
            self.assertLessEqual(values, {1, 2})


class TestAdaptiveSieve(unittest.TestCase):

    def test_generated_tree_matches_independent_residue_analysis(self):
        def brute_state(depth, residue):
            x = residue
            for _ in range(depth):
                x = _step_nonnegative(x)
            return x

        def check(state):
            analysis = analyze_residue_class(state.residue, state.depth)
            self.assertEqual(state.alpha, analysis.segment.alpha)
            self.assertEqual(state.beta, analysis.segment.beta)
            self.assertEqual(state.state_after_depth, brute_state(state.depth, state.residue))
            if state.depth < 7:
                for child in _sieve_children(state):
                    check(child)

        check(_SieveState(depth=0, residue=0, alpha=1, beta=0, state_after_depth=0))

    def test_small_depth_partition_is_exact(self):
        summary, certificates = adaptive_descent_sieve(8, keep_certificates=True)
        self.assertEqual(summary.certified_measure + summary.frontier_measure, 1)
        self.assertEqual(summary.certified_nodes, len(certificates))
        self.assertGreater(float(summary.certified_measure), 0.9)
        self.assertLess(float(summary.frontier_measure), 0.1)
        self.assertEqual(summary.certified_by_depth.get(1), 1)
        self.assertEqual(summary.exception_checks, 1)

    def test_certificate_nodes_really_contract(self):
        _, certificates = adaptive_descent_sieve(8, keep_certificates=True)
        for cert in certificates:
            modulus = 1 << cert.depth
            self.assertLess(cert.alpha, modulus)
            for exception in cert.exceptions:
                self.assertIsNotNone(steps_to_trivial_cycle(exception))


if __name__ == "__main__":
    unittest.main()
