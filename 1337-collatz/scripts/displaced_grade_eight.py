"""Enumerate grade-eight displaced entrance cylinders."""
from collections import Counter
from fractions import Fraction
import json


def run():
    p = 8
    power = [3 ** j for j in range(p + 1)]
    modulus = power[p]
    cap = 2 * p * (3 ** (p + 1)).bit_length()
    rows = []
    visited = 0

    def walk(h, l, r, d, s, x):
        nonlocal visited
        visited += 1
        if d == 0:
            return
        if l == r == p and d == -8:
            rows.append((h, x, s))
            return
        if h == cap or (r == p and d >= -8):
            return
        for e in (0, 1):
            f = (e + d) & 1
            ll, rr = l + e, r + f
            if ll > p or rr > p:
                continue
            lift = (e - s) & 1
            dd = (d + 9 * e * power[p - ll] - f * power[p - rr]) // 2
            ss = (3 ** e * (s + lift * power[l]) + e) // 2
            walk(h + 1, ll, rr, dd, ss, x + (lift << h))

    walk(0, 0, 0, modulus, 1, 1)
    rows.sort()
    weights = Counter()
    for h, _, s in rows:
        weights[s % modulus] += Fraction(modulus, 1 << h)
    peak = max(weights.values())
    return {
        "grade": p, "modulus": modulus, "proven_clock_bound": cap,
        "visited_prefixes": visited, "words": len(rows),
        "target_classes": len(weights),
        "clock_histogram": dict(sorted(Counter(h for h, _, _ in rows).items())),
        "maximum_fixed_target_coefficient": str(peak),
        "maximizing_classes": sorted(r for r, w in weights.items() if w == peak),
        "rows_clock_source_target": rows,
    }


if __name__ == "__main__":
    print(json.dumps(run(), separators=(",", ":")))
