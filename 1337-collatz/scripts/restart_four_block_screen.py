#!/usr/bin/env python3
"""Exact minimum even shifted target for each four-block inverse clock."""
import argparse
import json
from math import comb


def screen(limit):
    power3 = [3**i for i in range(limit + 1)]
    power2 = [1 << i for i in range(limit + 4)]
    rows = []
    for ell in range(1, limit + 1):
        modulus = power3[ell]
        inverse = [pow(p, -1, modulus) for p in power2[:ell + 4]]
        best = 2 * modulus + 2
        word = None
        count = 0
        relaxed = []
        relaxed_ceiling = 1 << max(0, ell - 2)
        for u in range(ell):
            for v in range(ell - u):
                for w in range(ell - u - v):
                    j = power2[v + w + 2] + power3[v] * power2[w + 1] + power3[v + w]
                    p = power3[u] * j * inverse[u + v + w + 3] % modulus
                    if p == 0:
                        p = 2 * modulus
                    elif p % 2:
                        p += modulus
                    count += 1
                    if p < relaxed_ceiling:
                        relaxed.append([u, v, w, ell - u - v - w, str(p)])
                    if p < best:
                        best = p
                        word = [u, v, w, ell - u - v - w]
        assert count == comb(ell + 2, 3)
        ceiling = 1 << max(0, ell - 4)
        rows.append({"ell": ell, "words": count, "minimum_even_shifted_target": str(best),
                     "first_minimizing_blocks": word, "strict_budget_ceiling": str(ceiling),
                     "candidate_below_ceiling": best < ceiling,
                     "candidates_at_budget_ell_plus_two": relaxed})
    return {"limit": limit, "words_total": sum(row["words"] for row in rows), "rows": rows}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--limit", type=int, default=128)
    args = parser.parse_args()
    if args.limit < 1:
        parser.error("--limit must be positive")
    print(json.dumps(screen(args.limit), separators=(",", ":")))
