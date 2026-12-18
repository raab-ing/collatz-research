"""First prefix with 27 times the odd count at most 17 times shortcut length."""

import json

from replay_weight_nine import BLOCK, CAP, enumerate_tree, step


def parity_blocks():
    table = []
    for residue in range(1 << BLOCK):
        remainder = residue
        odd_count = 0
        margins = []
        for length in range(1, BLOCK + 1):
            odd_count += remainder % 2
            remainder = step(remainder)
            margins.append(27 * odd_count - 17 * length)
        table.append((min(margins), margins, 3**odd_count, remainder))
    return table


def first_ratio(start, blocks):
    value = start
    margin = 0
    modulus = 1 << BLOCK
    for elapsed in range(0, CAP, BLOCK):
        quotient, residue = divmod(value, modulus)
        minimum, margins, coefficient, remainder = blocks[residue]
        if margin + minimum <= 0:
            return elapsed + next(j for j, offset in enumerate(margins, 1)
                                  if margin + offset <= 0)
        margin += margins[-1]
        value = coefficient * quotient + remainder
    return None


if __name__ == "__main__":
    report = enumerate_tree(first_ratio, parity_blocks)
    report["stopping_rule"] = "27 * odd_inputs <= 17 * shortcut_steps, with positive length"
    print(json.dumps(report, indent=2))
