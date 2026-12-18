"""Enumerate smaller-source cylinders on the four shallow-reserve rays."""

import json


def scan(h, limit, horizon):
    reserve = 2 * 3 ** (h - 1) - 1
    depth = reserve + 1
    powers = [3**i for i in range(horizon + 1)]
    modulus = powers[depth]
    rho = (1 - pow(2, -reserve, modulus)) % modulus
    cuts = [(0, 0, 0, "")]

    def prefix(d, e, r, word):
        if word.endswith("G"):
            cuts.append((d, e, r, word))
        if e < limit:
            prefix(2 * d + 1, e + 1, r, word + "F")
        if d % 3 == 0:
            prefix(2 * d // 3, e, r + 1, word + "G")

    prefix(1, 1, 0, "F")
    rows = []
    for a in (1, 2):
        base = (rho + a * powers[reserve]) % modulus
        hits = {}
        nodes = 0

        def suffix(b, e, q, k, r, word):
            nonlocal nodes
            nodes += 1
            coeff = 1 << (k + e + q)
            if coeff < powers[q]:
                ell = max(depth, q)
                z = base if q <= depth else b * pow(coeff, -1, powers[q]) % powers[q]
                hits.setdefault((ell, z), [k, r, word])
                return
            if e < limit:
                suffix(2 * b + powers[q], e + 1, q, k, r, word + "F")
            if q < horizon:
                common = powers[min(q + 1, depth)]
                if (coeff * base - b) % common == 0:
                    suffix(2 * b, e, q + 1, k, r, word + "G")

        for k in range(4):
            for d, e, r, word in cuts:
                suffix(d, e, 0, k, r, word)
        union = set()
        mass = 0
        for ell, z in sorted(hits):
            if not any((i, z % powers[i]) in union for i in range(depth, ell)):
                union.add((ell, z))
                mass += powers[horizon - ell]
        least = min(union, default=None)
        rows.append({
            "a": a, "base": base, "nodes": nodes, "distinct_crossing_cells": len(hits),
            "disjoint_cells": len(union),
            "conditional_mass": [mass, powers[horizon - depth]],
            "first_cell_and_witness": [*least, *hits[least]] if least else None,
        })
    return {"h": h, "even_cap": limit, "odd_horizon": horizon,
            "interior_cuts": len(cuts) - 1, "rows": rows}


if __name__ == "__main__":
    cases = ((2, 2, 9), (2, 3, 11), (2, 4, 12), (2, 5, 14), (2, 8, 19),
             (3, 10, 23), (3, 11, 24), (3, 12, 26), (3, 16, 33))
    print(json.dumps([scan(*case) for case in cases], indent=2))
