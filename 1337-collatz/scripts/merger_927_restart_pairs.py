#!/usr/bin/env python3
"""Count full binary cylinders where the pair v, 9v+2 synchronizes."""
import argparse
import json


def step(n):
    return (3*n+1)//2 if n % 2 else n//2


def phase_obstruction():
    K, H, offset, cap = 6, 28, 3, 2000
    modulus = 2**(H+2)
    u = ((3*2**H-1488)*pow(3**(8+K), -1, modulus)) % modulus + offset*modulus
    t = 3**K*u
    n = 927+4096*t
    odd_cofactor = (1488+6561*t)//2**H
    c = 3**H*odd_cofactor-1
    v, y = (c-2)//12, 3*(c//2)//2+1
    # y=(3(c/2)+1)/2 because c/2 is odd.
    def first_one(x):
        j = 0
        while x != 1 and j < cap:
            x, j = step(x), j+1
        if x != 1:
            raise SystemExit("phase-census orbit did not reach 1")
        return j
    return {"ternary_digits": K, "tail_length": H, "lift_offset": offset,
            "start": n, "v": v, "nine_v_plus_two": y,
            "cap": cap, "first_one": [first_one(v), first_one(y)]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--depth", type=int, default=16)
    depth = parser.parse_args().depth
    counts = [0]*(depth+1)
    first = {}
    for r in range(2**depth):
        x, y, p, q, wx, wy = r, 9*r+2, 0, 0, "", ""
        for d in range(1, depth+1):
            p += x % 2
            q += y % 2
            wx += "O" if x % 2 else "E"
            wy += "O" if y % 2 else "E"
            x, y = step(x), step(y)
            if x == y and p == q+2:
                counts[d] += 1
                first.setdefault(d, [r % 2**d, wx, wy, x])
                break
    rows = [{"clock": d, "first_cylinders": counts[d]//2**(depth-d),
             "example_residue_and_words": first[d]} for d in sorted(first)]
    print(json.dumps({"depth": depth, "covered_residues": sum(counts),
                      "total_residues": 2**depth, "first_arrivals": rows,
                      "unequal_phase": phase_obstruction()}, indent=2))


if __name__ == "__main__":
    main()
