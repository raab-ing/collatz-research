#!/usr/bin/env python3
"""Scan possible endpoints of low-slope inverse paths from shifted label -1."""
import argparse
import json


def scan(max_label, max_steps):
    counts = dict(hit=0, repeat=0, timeout=0, contracting=0)
    min_cycle_labels = set()
    longest = 0
    best = None
    for start in range(2, max_label + 1):
        state = start
        steps = odd_inverses = 0
        seen = {}
        while state != 1 and state not in seen and steps < max_steps:
            seen[state] = steps
            steps += 1
            if state % 2 == 0:
                state = 3 * state // 2
                odd_inverses += 1
            else:
                state = (state - 1) // 2
        longest = max(longest, steps)
        if state == 1:
            counts["hit"] += 1
            num, den = 2**steps, 3**odd_inverses
            counts["contracting"] += num < den
            if best is None or num * best["denominator"] < best["numerator"] * den:
                best = dict(label=start, steps=steps, odd_inverses=odd_inverses,
                            numerator=num, denominator=den)
        elif state in seen:
            counts["repeat"] += 1
            min_cycle_labels.add(min(d for d, t in seen.items() if t >= seen[state]))
        else:
            counts["timeout"] += 1
    return dict(max_label=max_label, max_steps=max_steps, counts=counts,
                longest=longest, cycle_minimum_labels=sorted(min_cycle_labels),
                least_slope_hit=best)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-label", type=int, default=1_333_334)
    parser.add_argument("--max-steps", type=int, default=4096)
    args = parser.parse_args()
    print(json.dumps(scan(args.max_label, args.max_steps), sort_keys=True))
