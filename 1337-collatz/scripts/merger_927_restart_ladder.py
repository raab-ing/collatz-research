#!/usr/bin/env python3
"""Three seeded arms, a fixed-clock cutoff for deeper arms, and the phase case."""
from itertools import product
import json
from pathlib import Path


def step(x):
    return (3*x+1)//2 if x % 2 else x//2


def arcs(w, count):
    x = [w]
    for _ in range(count):
        x.append(9*x[-1]+2)
    return x


def scaled_sum(bits):
    d = len(bits)
    q = 0
    out = 0
    for i, bit in enumerate(bits):
        out += 2**i*3**(d-q)
        q += bit
    return out


def main():
    depth = 16
    tried = [0, 0, 0]
    union = [0, 0, 0]
    examples = [None, None, None]
    for w in range(2**depth):
        x, p, first = arcs(w, 3), [0]*4, [None]*3
        for d in range(1, depth+1):
            for i in range(4):
                p[i] += x[i] % 2
                x[i] = step(x[i])
            for k in range(1, 4):
                if first[k-1] is None and x[3-k] == x[3] and p[3-k] == p[3]+2*k:
                    first[k-1] = d
        hit = False
        for j in range(3):
            if first[j] is not None:
                tried[j] += 1
                if not hit and examples[j] is None:
                    examples[j] = [w, first[j]]
                hit = True
            union[j] += hit
    # For distance four, the first three bits agree and the fourth differs.
    could_pass = 0
    r = depth-4
    for prefix in product((0, 1), repeat=3):
        for u in (0, 1):
            for q in range(r+1):
                p = q+8+1-2*u
                if 0 <= p <= r:
                    lower = [*prefix, u]+[1]*p+[0]*(r-p)
                    upper = [*prefix, 1-u]+[0]*(r-q)+[1]*q
                    could_pass += 9**4*scaled_sum(lower) <= scaled_sum(upper)
    higher_bound = 9**5*3*(3**depth-2**depth) > (2**depth-1)*3**depth

    path = Path("results/merger-927-restart-pairs.json")
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--phase-witness", type=Path, default=path)
    fixture = json.loads(parser.parse_args().phase_witness.read_text())["unequal_phase"]
    y, w = fixture["nine_v_plus_two"], fixture["v"]
    cap = 2000
    phase_rows = []
    for k in range(1, fixture["tail_length"]//2+1):
        x, z, p, q = w, y, 0, 0
        hit_x = hit_y = None
        first_equal = None
        for d in range(cap+1):
            if x == 1 and hit_x is None:
                hit_x = d
            if z == 1 and hit_y is None:
                hit_y = d
            if x == z and first_equal is None:
                first_equal = [d, p-q]
            if hit_x is not None and hit_y is not None:
                break
            p, q, x, z = p+x%2, q+z%2, step(x), step(z)
        if hit_x is None or hit_y is None:
            raise SystemExit("phase check did not finish")
        phase_rows.append([k, hit_x, hit_y, first_equal])
        if k < fixture["tail_length"]//2:
            w = (w-2)//9
    print(json.dumps({"depth": depth, "per_arm_hits": tried, "union": union,
                      "examples_from_deepest_seed": examples,
                      "fourth_rung_extremal_survivors": could_pass,
                      "fifth_and_deeper_excluded": higher_bound,
                      "phase_cap": cap, "phase_rows": phase_rows}, indent=2))


if __name__ == "__main__":
    main()
