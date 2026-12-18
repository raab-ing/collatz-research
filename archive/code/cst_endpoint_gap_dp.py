"""Exact endpoint-residue distributions modulo 27 for strict critical layers.

The endpoint class depends on the two backward gaps between the last three
ones modulo ord_27(2)=18.  A finite automaton tracks those gaps exactly.
"""

import json
import time
from collections import Counter, defaultdict
from pathlib import Path

from cst_exceptional_layers import upper_records_through_weight
from cst_inverse_rotation_law import correction_weight, inverse_residue


def endpoint_class_from_gaps(g1, g2):
    inv2 = pow(2, -1, 27)
    return (inv2 + 3 * pow(2, -(g1 + 1), 27) + 9 * pow(2, -(g1 + g2 + 1), 27)) % 27


def critical_endpoint_gap_distribution(length, crossing_weight):
    """Return exact counts of endpoint z mod 27 for critical terminal words.

    Counts positive parent words of length length-1 and weight crossing_weight,
    then appends the terminal one.  State entries are (weight,a,b,c), where a
    is distance since the most recent one modulo 18, b is the previous gap
    modulo 18, and c is the gap before that modulo 18.
    """
    parent_length = length - 1
    # Positive words begin 11.  After positions 0,1: last gap is 1; no earlier
    # gap exists.  The c=0 sentinel is harmless for final weights above three.
    dp = {(2, 0, 1, 0): 1}
    for pos in range(2, parent_length):
        npos = pos + 1
        nd = defaultdict(int)
        for (w, a, b, c), count in dp.items():
            aa = (a + 1) % 18
            if 3 ** w >= 2 ** npos:
                nd[(w, aa, b, c)] += count
            nw = w + 1
            if 3 ** nw >= 2 ** npos:
                # A new one makes the elapsed distance a+1 the newest gap.
                nd[(nw, 0, aa, b)] += count
        dp = nd
    counts = Counter()
    total = 0
    # Append the forced terminal one at position length-1.
    for (w, a, b, c), count in dp.items():
        if w != crossing_weight:
            continue
        g1 = (a + 1) % 18  # gap from penultimate one to terminal one
        g2 = b % 18        # gap from antepenultimate to penultimate one
        residue = endpoint_class_from_gaps(g1, g2)
        counts[residue] += count
        total += count
    return counts, total


def brute_distribution(length, target_weight):
    counts = Counter()
    total = 0

    def rec(bits, weight):
        nonlocal total
        pos = len(bits)
        if pos == length:
            if weight == target_weight and bits[-1] == 1:
                q, w = correction_weight(bits)
                x = inverse_residue(bits)
                z = (3 ** w * x + q) // (1 << length)
                counts[z % 27] += 1
                total += 1
            return
        for bit in (0, 1):
            nw = weight + bit
            if 3 ** nw >= 2 ** (pos + 1):
                rec(bits + [bit], nw)

    rec([], 0)
    return counts, total


def main():
    start = time.time()
    validation = []
    for length, d in [(5, 3), (8, 5), (27, 17)]:
        got, total = critical_endpoint_gap_distribution(length, d)
        want, brute_total = brute_distribution(length, d + 1)
        validation.append({
            "length": length,
            "crossing_weight": d,
            "dp_total": total,
            "bruteforce_total": brute_total,
            "matches": dict(got) == dict(want),
        })
    rows = []
    for rec in upper_records_through_weight(200):
        length = rec["length"]
        d = rec["weight"]
        if length not in (5, 8, 27, 46, 65, 149):
            continue
        counts, total = critical_endpoint_gap_distribution(length, d)
        endpoint_phase = sum(
            count * complex(
                __import__('math').cos(2 * __import__('math').pi * residue / 27),
                __import__('math').sin(2 * __import__('math').pi * residue / 27),
            )
            for residue, count in counts.items()
        ) / total
        rows.append({
            "length": length,
            "crossing_weight": d,
            "total": str(total),
            "distribution": {str(k): str(v) for k, v in sorted(counts.items())},
            "proportions": {str(k): v / total for k, v in sorted(counts.items())},
            "endpoint_first_factor_population_normalized": abs(endpoint_phase),
        })
    failures = [row for row in validation if not row["matches"] or row["dp_total"] != row["bruteforce_total"]]
    out = {
        "schema": "cst-endpoint-gap-distribution/v1",
        "validation": validation,
        "validation_failures": failures,
        "rows": rows,
        "seconds": time.time() - start,
    }
    path = Path("data/cst-endpoint-gap-distribution.json")
    path.write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps({
        "validation_failures": len(failures),
        "rows": [(r["length"], r["endpoint_first_factor_population_normalized"]) for r in rows],
        "seconds": out["seconds"],
        "path": str(path),
    }, indent=2))


if __name__ == "__main__":
    main()
