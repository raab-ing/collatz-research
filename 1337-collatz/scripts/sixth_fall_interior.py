"""Exact bounded-even scans for four upward Collatz rays."""

import argparse
import json


def scan(h=23, even_cap=32, odd_cap=60, include_anchors=False):
    reserve = 2 * 3 ** (h - 1) - 1
    if reserve < odd_cap:
        raise ValueError("not enough ternary precision in the reserve")
    powers = [3**q for q in range(odd_cap + 1)]
    moduli = powers[::-1]
    root_mod = moduli[0]
    z = (1 - pow((root_mod + 1) // 2, reserve, root_mod)) % root_mod
    prefix_count = 0
    cut_count = 0
    max_r = 0
    ks = tuple(range(4))
    suffix_counts = [0] * len(ks)
    crossings = [[] for _ in ks]
    path = []
    by_depth = {}
    threshold = [
        [
            [(1 << (k + e + q)) < powers[q] for q in range(odd_cap + 1)]
            for e in range(even_cap + 1)
        ]
        for k in ks
    ]

    def suffix(u, e, q, ray, cut_depth, cut_magnitude):
        suffix_counts[ray] += 1
        if threshold[ray][e][q]:
            crossings[ray].append({"r": cut_depth, "e": e, "q": q,
                                   "cut_magnitude": cut_magnitude,
                                   "word": "".join(path)})
            return
        if e < even_cap:
            path.append("F")
            suffix((2 * u - 1) % moduli[q], e + 1, q, ray, cut_depth, cut_magnitude)
            path.pop()
        if q < odd_cap and u % 3 == 0:
            path.append("G")
            suffix(2 * (u // 3) % moduli[q + 1], e, q + 1, ray, cut_depth, cut_magnitude)
            path.pop()

    def prefix(d, e, r, at_odd):
        nonlocal prefix_count, cut_count, max_r
        prefix_count += 1
        if at_odd:
            cut_count += 1
            max_r = max(max_r, r)
            by_depth[r] = by_depth.get(r, 0) + 1
            for ray, k in enumerate(ks):
                suffix(((z << (k + e)) - d) % root_mod, e, 0, ray, r, d)
        if e < even_cap:
            path.append("F")
            prefix(2 * d + 1, e + 1, r, False)
            path.pop()
        if d % 3 == 0:
            path.append("G")
            prefix(2 * (d // 3), e, r + 1, True)
            path.pop()

    path.append("F")
    prefix(1, 1, 0, False)  # Fresh first F from zero is reflected label one.
    result = {
        "h": h, "even_cap": even_cap, "surplus_odd_cap": odd_cap,
        "prefix_nodes": prefix_count, "cuts": cut_count, "maximum_cut_depth": max_r,
        "cuts_by_depth": dict(sorted(by_depth.items())),
        "rays": [
            {"k": k, "suffix_nodes": suffix_counts[i], "crossings": crossings[i]}
            for i, k in enumerate(ks)
        ],
    }
    if include_anchors:
        path.clear()
        anchors = []
        for ray, k in enumerate(ks):
            suffix_counts[ray] = 0
            crossings[ray] = []
            suffix((z << k) % root_mod, 0, 0, ray, 0, 0)
            anchors.append({"k": k, "nodes": suffix_counts[ray],
                            "crossings": crossings[ray]})
        result["anchors"] = anchors
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--small-reserves", action="store_true")
    args = parser.parse_args()
    if args.small_reserves:
        residuals = (4, 7, 8, 10, 11, 12, 14, 15, 16)
        report = [scan(h, 23, 45, include_anchors=True) for h in residuals]
    else:
        report = scan()
    print(json.dumps(report, indent=2))
