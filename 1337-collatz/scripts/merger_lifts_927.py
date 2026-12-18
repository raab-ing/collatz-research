#!/usr/bin/env python3
"""Exhaust selected incoming odd budgets on the binary lifts of 927."""
import argparse
from collections import Counter
import json
from pathlib import Path

DEPTH = 18
BINARY = 2**DEPTH
LOWER = 50000


def sites(r, modulus):
    x, delta, odds, word = r, modulus, 0, ""
    for a in range(DEPTH + 1):
        yield a, x, delta, odds, word
        odd = x % 2
        x, delta = ((3*x+1)//2, 3*delta//2) if odd else (x//2, delta//2)
        odds += odd
        word += "O" if odd else "E"


def find(r, modulus, x, delta, odds, clock, mode):
    # The reverse word is read from the target back toward the visitor.
    stack = [(x, delta, 0, 0, "")]
    while stack:
        v, d, time, q, word = stack.pop()
        all_lifts = v < r and d <= modulus
        if all_lifts or (mode == "any" and (v < r or d < modulus)):
            return time, q, word, all_lifts
        if time == clock:
            continue
        z = min(clock-time, odds-q)
        if mode == "any":
            # At most z odd inverses remain; even inverses only increase
            # the slope and the intercept-plus-one compared with no step.
            if 2**z*d >= 3**z*modulus and 2**z*(v+1) > 3**z*r:
                continue
        elif 2**z*d > 3**z*modulus or 2**z*(v+1) > 3**z*r:
            continue
        stack.append((2*v, 2*d, time+1, q, word+"E"))
        if q < odds and v % 3 == 2:
            stack.append(((2*v-1)//3, 2*d//3, time+1, q+1, word+"O"))
    return None


def last_clock(q):
    # A first crossing below n requires 2^b(2N-1)^q < 3^q(2N)^q.
    lo, hi = (2*LOWER-1)**q, (6*LOWER)**q
    return ((hi-1)//lo).bit_length()-1


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--certificate", type=Path,
                        default=Path("results/merger-depth-12.json"))
    data = json.loads(parser.parse_args().certificate.read_text())
    if 927 not in data["binary_residues_without_these_prefix_mergers"]:
        raise SystemExit("wrong binary certificate")
    ternary = set(data["remaining_start_residues_mod9"])
    descent_count, binary_hits, remaining = 0, [], []
    for i in range(64):
        r = 927 + 4096*i
        trace = list(sites(r, BINARY))
        descent = any(x < r and d <= BINARY for _, x, d, _, _ in trace)
        descent_count += descent
        merger = None
        if not descent:
            for a, x, d, q, _ in trace:
                hit = find(r, BINARY, x, d, q, a, "all")
                if hit:
                    merger = [i, a, hit[0], hit[1], hit[2]]
                    break
            if merger:
                binary_hits.append(merger)
            else:
                remaining.append(i)
                if r < LOWER or any(x <= r or d < BINARY
                                    for _, x, d, _, _ in trace[1:]):
                    raise SystemExit("unproved climbing hypothesis")
    summaries = []
    for L in (3, 5, 6):
        modulus = BINARY*3**L
        count, full, kinds = 0, 0, Counter()
        for i in remaining:
            for t in range(3**L):
                r = 927 + 4096*i + BINARY*t
                if r % 9 not in ternary:
                    continue
                count += 1
                for a, x, d, s, word in sites(r, modulus):
                    hit = find(r, modulus, x, d, s+L, last_clock(s+L), "any")
                    if hit:
                        b, q, rev, all_lifts = hit
                        full += all_lifts
                        kinds[a, b, q-s, r % 3**max(0, q-s), word, rev] += 1
                        break
        summaries.append({"excess_cap": L, "classes": count,
                          "some_lift": sum(kinds.values()), "all_lifts": full,
                          "kinds": [[*key, val] for key, val in sorted(kinds.items())]})
    print(json.dumps({"selector_binary_parents": sum(r % 128 == 31 for r in data["binary_residues_without_these_prefix_mergers"]),
                      "binary_depth": DEPTH, "lower_bound": LOWER,
                      "descents": descent_count, "binary_mergers": binary_hits,
                      "remaining_indices": remaining, "mixed": summaries}, indent=2))


if __name__ == "__main__":
    main()
