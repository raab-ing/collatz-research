import unittest

from cst import iter_admissible_positions, power3, sigma, solution_for_positions
from cst_inheritance import inheritance_law
from cst_recurrence import child_transition


class TestInheritance(unittest.TestCase):
    def test_tailwidth_is_new_deficit_plus_one(self):
        for n in range(1, 12):
            for positions, _ in iter_admissible_positions(n + 1):
                law = inheritance_law(n, positions[-1])
                if law.tailwidth:
                    self.assertEqual(law.new_positional_deficit, law.tailwidth - 1)

    def test_realizer_modular_inheritance_small_layers(self):
        checked = 0
        for n in range(1, 8):
            modulus = 1 << sigma(n)
            inverse = pow(power3(n + 1) % modulus, -1, modulus)
            parents = {
                positions: solution_for_positions(n, positions, correction, inverse)
                for positions, correction in iter_admissible_positions(n)
            }
            for positions, _ in iter_admissible_positions(n + 1):
                parent = parents[positions[:-1]]
                transition = child_transition(n, parent.x, parent.y, positions[-1])
                law = inheritance_law(n, positions[-1])
                self.assertEqual(
                    (transition.x - parent.x) % law.inheritance_modulus,
                    0,
                )
                checked += 1
        self.assertGreater(checked, 100)


if __name__ == "__main__":
    unittest.main()
