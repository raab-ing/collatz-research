#!/usr/bin/env python3
"""Directed replay of the cap-20 uniform protected-tree weight."""
from array import array
import json

S = 1 << 37
CAP = 20
EDGES = tuple(
    tuple((1 << e, 2 * e) for e in range(1, CAP + 1)
          if ((1 << e) * p - 1) % 9 in (3, 6))
    for p in range(9)
)


def scan(depth, bottom):
    child = array("Q", (0, bottom, bottom))
    m = 3
    for d in range(1, depth + 1):
        m *= 3
        table = array("Q", (0,)) * m
        full_min = protected_min = 1 << 62
        argmin = 0
        for base in range(0, m, 9):
            for r in (1, 2, 4, 5, 7, 8):
                p = base + r
                total, largest = S, 0
                for power, shift in EDGES[r]:
                    q = ((power * p - 1) % m) // 3
                    branch = (9 * child[q]) >> shift
                    total += branch
                    largest = max(largest, branch)
                table[p] = min(512 * S, total)
                full_min = min(full_min, total)
                if total - largest < protected_min:
                    protected_min, argmin = total - largest, p
        child = table
    return dict(modulus=m, units=2*m//3, full_min=full_min,
                protected_min=protected_min, protected_argmin=argmin)


def main():
    lower = scan(7, S)
    bottom = 1047*S//1000
    if bottom > lower["full_min"]:
        raise ArithmeticError("unpruned bottom score")
    top = scan(13, bottom)
    v = top["protected_min"]
    D, q = 10**15, 4**6
    excess = (v*D - S*(D + 2663507662498 + 251000000))*q**13 - S*D*9**13
    if excess <= 0:
        raise ArithmeticError("directed uniform gain")
    print(json.dumps(dict(scale=S, cap=CAP, lower=lower, bottom=bottom,
                          top=top, gain_cross_product=excess),
                     indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
