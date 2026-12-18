#!/usr/bin/env python3
"""Exact inverse odd-rank cost over ternary unit classes."""
import argparse
import json


def sweep(max_depth):
    modulus = 3
    costs = bytearray((255, 0, 0))
    out = []
    for depth in range(1, max_depth + 1):
        new_modulus = modulus * 3
        next_costs = bytearray([255]) * new_modulus
        # The universal four-step single-branch construction supplies this cap.
        cap = 4 * depth
        unit_inverse = pow(2, -1, new_modulus)
        inverse_powers = [1]
        for _ in range(cap):
            inverse_powers.append(inverse_powers[-1] * unit_inverse % new_modulus)
        for residue in range(1, modulus):
            if residue % 3 == 0:
                continue
            previous_cost = costs[residue]
            numerator = 3 * residue + 1
            for exponent in range(1, cap - previous_cost + 1):
                target = numerator * inverse_powers[exponent] % new_modulus
                candidate = previous_cost + exponent
                if candidate < next_costs[target]:
                    next_costs[target] = candidate
        next_costs[::3] = bytes(new_modulus // 3)
        worst = max(next_costs)
        if worst > cap:
            raise RuntimeError(f"unreached unit at depth {depth}")
        out.append(dict(depth=depth, modulus=new_modulus, worst=worst,
                        smallest_worst=next_costs.index(worst),
                        worst_class_count=next_costs.count(worst)))
        modulus, costs = new_modulus, next_costs
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--depth", default=13, type=int, choices=range(1, 15))
    args = parser.parse_args()
    print(json.dumps(sweep(args.depth), indent=2))


if __name__ == "__main__":
    main()
