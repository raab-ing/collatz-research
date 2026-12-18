#!/usr/bin/env python3
"""Exact cap-24 paths missed by the cap-20 uniform density certificate."""
import json


def certificate(depth=6, cap=24):
    # Both tables have denominator 4**(cap*d). Q counts paths with a label >20.
    A, Q = {1: 1, 2: 1}, {1: 0, 2: 0}
    unit = 4**cap
    scale = 1
    for d in range(1, depth+1):
        scale *= unit
        mod = 3**(d+1)
        factors = [(pow(2, e, mod), 9*4**(cap-e), e > 20)
                   for e in range(1, cap+1)]
        new_a, new_q = {}, {}
        for t in range(1, mod):
            if t % 3 == 0:
                continue
            all_weights, new_weights = scale, []
            for factor, score, late in factors:
                x = (factor*t-1) % mod
                if x % 9 not in (3, 6):
                    continue
                p = x//3
                all_weights += score*A[p]
                new_weights.append(score*(A[p] if late else Q[p]))
            total = sum(new_weights)
            new_a[t], new_q[t] = all_weights, total
            if d == depth:
                row = (total-max(new_weights), t)
                if t == 1:
                    best = row
                else:
                    best = min(best, row)
        A, Q = new_a, new_q
    return {"depth": depth, "label_cap": cap, "missing_labels": [21, 24],
            "protected_score": best[0], "score_denominator": scale,
            "residue_at_minimum": best[1], "residue_modulus": mod}


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
