import unittest
from fractions import Fraction

from cst import iter_admissible_positions, sigma
from cst_chain import (
    chain_decompose,
    concatenate_correction,
    concatenate_memory,
    correction_of_bits,
    normalized_memory_of_bits,
    class_id_of_bits,
    concatenate_class_id,
    rotated_split_class_id,
)


class TestChain(unittest.TestCase):
    def test_chain_reassembles_words(self):
        for n in range(2, 13):
            k = sigma(n)
            for positions, _q in list(iter_admissible_positions(n))[:25]:
                bits = tuple(int(i in positions) for i in range(k))
                blocks = chain_decompose(bits)
                rebuilt = (1,) + tuple(bit for block in blocks for bit in block.bits)
                self.assertEqual(rebuilt, bits)
                self.assertEqual(sum(block.order for block in blocks), n)

    def test_concatenation_correction_and_memory(self):
        a = (1, 1, 0, 1, 1, 0, 1, 0)
        cut = 3
        left, right = a[:cut], a[cut:]
        qa, qb = correction_of_bits(left), correction_of_bits(right)
        direct = correction_of_bits(a)
        glued = concatenate_correction(qa, qb, len(left), sum(right))
        self.assertEqual(direct, glued)
        ma, mb = normalized_memory_of_bits(left), normalized_memory_of_bits(right)
        self.assertEqual(
            normalized_memory_of_bits(a),
            concatenate_memory(ma, mb, len(left), sum(left)),
        )

    def test_concatenated_class_id_lift_rule(self):
        examples = [
            ((1, 1, 0), (1, 0)),
            ((1, 1, 0, 1), (1, 1, 0)),
            ((1, 0), (1, 1, 0, 1, 0)),
            ((1, 1, 0, 1, 0), (1, 0)),
        ]
        for left, right in examples:
            x, _y, _q = class_id_of_bits(left + right)
            xa, ya, _qa = class_id_of_bits(left)
            xb, _yb, _qb = class_id_of_bits(right)
            self.assertEqual(
                x,
                concatenate_class_id(xa, ya, xb, len(left), len(right), sum(left)),
            )

    def test_chain_concatenated_class_ids(self):
        for n in range(2, 11):
            k = sigma(n)
            for positions, _q in list(iter_admissible_positions(n))[:10]:
                bits = tuple(int(i in positions) for i in range(k))
                blocks = chain_decompose(bits)
                current = (1,)
                xcur, ycur, _ = class_id_of_bits(current)
                for block in blocks:
                    xb, _yb, _ = class_id_of_bits(block.bits)
                    xcur = concatenate_class_id(
                        xcur, ycur, xb, len(current), len(block.bits), sum(current)
                    )
                    current += block.bits
                    ycur = class_id_of_bits(current)[1]
                self.assertEqual(xcur, class_id_of_bits(bits)[0])

    def test_rotation_is_swapped_concatenation(self):
        from cst import power3, solution_for_positions
        from cst_rotation import correction_from_positions
        for n in [5, 8]:
            k = sigma(n)
            d = n + 1
            modulus = 1 << k
            inv = pow(power3(d) % modulus, -1, modulus)
            for positions, _q in list(iter_admissible_positions(n))[:10]:
                bits = tuple(int(i in positions) for i in range(k))
                for cut in range(1, k):
                    left, right = bits[:cut], bits[cut:]
                    if not any(left) or not any(right):
                        continue
                    xa, ya, _ = class_id_of_bits(left)
                    xb, yb, _ = class_id_of_bits(right)
                    predicted = rotated_split_class_id(
                        xa, ya, xb, yb, len(left), len(right), sum(left), sum(right)
                    )
                    rotated = right + left
                    rp = tuple(i for i, bit in enumerate(rotated) if bit)
                    qrot = correction_from_positions(rp, d)
                    actual = (-inv * qrot) % modulus or modulus
                    self.assertEqual(predicted, actual)


if __name__ == "__main__":
    unittest.main()
