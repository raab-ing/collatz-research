import unittest

from cst import iter_admissible_positions, sigma
from cst_residue_tree import (
    descent_margin,
    iter_first_crossing_states,
    iter_pruned_candidates,
    lift_trace,
    maximal_corrections,
)


def accelerated_step(x):
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def crossing_bits(x):
    bits = []
    value = x
    while True:
        bits.append(value & 1)
        value = accelerated_step(value)
        weight = sum(bits)
        length = len(bits)
        if (1 << length) > 3**weight:
            return bits


class TestResidueTree(unittest.TestCase):
    def test_terminal_counts_match_position_tree(self):
        for weight in range(2, 11):
            n = weight - 1
            expected = sum(1 for _ in iter_admissible_positions(n))
            length = sigma(n)
            states = list(iter_first_crossing_states(length, weight, include_one=True))
            self.assertEqual(len(states), expected)

    def test_terminal_pairs_match_position_tree(self):
        for weight in range(2, 9):
            n = weight - 1
            length = sigma(n)
            expected = sorted(
                (
                    __import__("cst").solution_for_positions(
                        n,
                        positions,
                        additive_sum,
                        pow(3 ** (n + 1) % (1 << length), -1, 1 << length),
                    ).x,
                    additive_sum,
                )
                for positions, additive_sum in iter_admissible_positions(n)
            )
            actual = sorted(
                (state.residue, state.correction)
                for state in iter_first_crossing_states(length, weight, include_one=True)
            )
            self.assertEqual(actual, expected)

    def test_maximal_corrections_match_positionwise_maxima(self):
        maxima, powers, bounds = maximal_corrections(12)
        for weight in range(1, 13):
            positions = tuple(b - 1 for b in bounds[1:weight + 1])
            correction = sum(
                3 ** (weight - i) * (1 << alpha)
                for i, alpha in enumerate(positions, start=1)
            )
            self.assertEqual(maxima[weight], correction)

    def test_lift_trace_bits_reconstruct_small_realizers(self):
        for x in (27, 47, 63, 91):
            bits = crossing_bits(x)
            rows, terminal = lift_trace(bits)
            self.assertEqual(terminal.residue, x)
            reconstructed = 1 + sum(lift << t for t, bit, parity, lift, residue in rows)
            self.assertEqual(reconstructed, x)

    def test_hikawa_low_candidate_layers_34_and_37(self):
        for weight, cutoff, expected in (
            (34, 103, [(47, 1), (63, 2)]),
            (37, 32, [(27, 4)]),
        ):
            length = (3**weight).bit_length()
            leaves, visited, cuts = iter_pruned_candidates(
                length,
                weight,
                cutoff,
                include_nondescending=True,
                use_completion_pruning=False,
            )
            self.assertEqual([(r, margin) for r, margin, q in leaves], expected)
            self.assertTrue(all(descent_margin(type("S", (), {"residue": r, "correction": q}), length, weight) == margin for r, margin, q in leaves))


if __name__ == "__main__":
    unittest.main()
