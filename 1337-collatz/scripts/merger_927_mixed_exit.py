#!/usr/bin/env python3
"""Replay an affine mixed-prefix exit outside the 927 restart ladder."""
import argparse
import json
from pathlib import Path

from merger_927_even_obstruction import (first_below_shift, largest_contraction,
                                         signed_caps)

START = 180500631575004063
REVERSE = "OEOOOOOOOOOOOOOOOOOOOOOOOOOOOOOEOEEEEEOOEOOEOOOEOOOEOOOEOOOOO"


def step(x):
    return (3*x+1)//2 if x % 2 else x//2


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--certificate', type=Path, default=Path('results/merger-depth-12.json'))
    data = json.loads(parser.parse_args().certificate.read_text())
    n, a, H = START, 42, 28
    y, p, B, C, D = n, 0, 0, 1, 1
    original = ""
    trace = [n]
    for _ in range(a):
        odd = y % 2
        original += "O" if odd else "E"
        if odd:
            B, C, p = 3*B+D, 3*C, p+1
        y = step(y)
        trace.append(y)
        D *= 2
    m = y
    for letter in REVERSE:
        if letter == "O":
            if m % 3 != 2:
                raise SystemExit("illegal odd inverse")
            m = (2*m-1)//3
        else:
            m *= 2
    b, q = len(REVERSE), REVERSE.count("O")
    Hs = []
    v = (y-2)//9
    for k in range(1, H//2+1):
        x, z, r, s = v, y, 0, 0
        for d in range(1, 17):
            r, s, x, z = r+x%2, s+z%2, step(x), step(z)
            if x == z and r == s+2*k:
                Hs.append([k, d])
                break
        if k < H//2:
            if v % 9 != 2:
                raise SystemExit("bad ladder rung")
            v = (v-2)//9
    cap = 11
    miss, nodes = first_below_shift(y, n, cap, signed_caps(cap))
    q0 = 0
    while (y+1)*2**(cap+q0) >= 2*3**q0:
        q0 += 1
    precision = q0-p
    largest = largest_contraction(-(a-p), cap-(a-p))

    shared, z = 0, y
    for letter in REVERSE:
        if shared == a:
            break
        nxt = (2*z-1)//3 if letter == "O" else 2*z
        if nxt != trace[a-shared-1]:
            break
        z, shared = nxt, shared+1
    a2, b2 = a-shared, b-shared
    p2 = original[:a2].count("O")
    q2 = REVERSE[shared:].count("O")
    modulus = 2**a2*3**(q2-p2)
    k, r = divmod(n, modulus)
    m0 = m-k*2**b2
    zr, s, good = r, 0, True
    for j in range(1, a2+1):
        s += zr % 2
        zr = step(zr)
        good &= zr > r and 3**s > 2**j
    zm = m0
    for _ in range(b2):
        zm = step(zm)
    trim = {"shared_suffix": shared, "original_clock": a2, "incoming_clock": b2,
            "original_odds": p2, "incoming_odds": q2, "original_residue": r,
            "smaller_source": m0, "modulus": modulus, "site": zr, "equal": zr == zm,
            "all_original_prefixes_expand": good,
            "retained_binary_parents": [i for i in data["binary_residues_without_these_prefix_mergers"]
                                       if i % 2**a2 == r % 2**a2]}
    # Any contracting return has height at most largest*(n+B/C).
    print(json.dumps({"start": n, "original_clock": a, "original_odds": p,
                      "original_word": original, "site": y,
                      "smaller_source": m, "incoming_clock": b,
                      "incoming_odds": q, "incoming_evens": b-q,
                      "reverse_word": REVERSE, "ladder_hits_by_16": Hs,
                      "minimum_even_at_site": b-q if miss is None else None,
                      "lower_budget_nodes": nodes,
                      "required_ternary_precision_for_minimum": precision,
                      "transport_gap_suffices": largest*(n*C+B) < n*C, "trimmed_selector": trim}, indent=2))


if __name__ == "__main__":
    main()
