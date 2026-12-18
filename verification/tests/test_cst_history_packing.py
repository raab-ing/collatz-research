import unittest

from cst_history_packing import incoming_residue3, run_placements, positions_of_ones


def accelerated_step(x):
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def orbit_bits(x, length):
    bits = []
    value = x
    for _ in range(length):
        bits.append(value & 1)
        value = accelerated_step(value)
    return bits


def orbit_values(x, length):
    values = [x]
    for _ in range(length):
        values.append(accelerated_step(values[-1]))
    return values


class TestHistoryPacking(unittest.TestCase):
    def test_incoming_residue_matches_actual_orbits(self):
        for seed, length in ((27, 20), (47, 20), (91, 15)):
            bits = orbit_bits(seed, length)
            values = orbit_values(seed, length)
            positions = positions_of_ones(bits)
            for index in range(2, min(len(positions), 8)):
                used = min(index, 3)
                history = tuple(
                    positions[z + 1] - positions[z]
                    for z in range(index - used, index)
                )
                expected = values[positions[index]] % (3**used)
                self.assertEqual(incoming_residue3(history), expected)

    def test_joint_congruences_match_actual_odd_run_values(self):
        for seed, length in ((27, 30), (47, 30), (63, 30)):
            bits = orbit_bits(seed, length)
            values = orbit_values(seed, length)
            for placement in run_placements(bits, 4):
                x = values[placement.start]
                self.assertEqual(x % placement.modulus2, placement.residue2)
                self.assertEqual(x % placement.modulus3, placement.residue3)
                self.assertEqual(x % placement.stride, placement.residue)

    def test_known_stride_example_shape(self):
        # At depth one, a run of length ell has stride 2^(ell+1)*3.
        bits = [1, 1, 0, 1, 1, 1, 0]
        placements = run_placements(bits, 1)
        self.assertEqual(placements[0].stride, 2 ** (placements[0].run_length + 1))
        if len(placements) > 1:
            self.assertEqual(placements[1].stride, 3 * 2 ** (placements[1].run_length + 1))


if __name__ == "__main__":
    unittest.main()
