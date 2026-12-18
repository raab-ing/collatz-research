"""Exact upper-record/rational-Dyck layer classification.

A strict upper-record pair (k,d) is a positive upper approximation k/d>alpha
whose bit error epsilon=k-d alpha is smaller than every earlier positive upper
error.  The manuscript's strip argument proves that coefficient positivity and
chord positivity then coincide.  This module tabulates those layers exactly and
revalidates the strip emptiness criterion.
"""

import json
import math
import time
from math import comb, gcd

from cst_cycle_count import chord_irrational_strip_witness

ALPHA = math.log2(3)


def upper_records_through_weight(max_weight):
    rows = []
    best = None
    for d in range(1, max_weight + 1):
        k = math.ceil(d * ALPHA)
        # ceil is exact enough here only as a locator; correct it integrally.
        while 2 ** k < 3 ** d:
            k += 1
        while k > 1 and 2 ** (k - 1) >= 3 ** d:
            k -= 1
        # An upper approximation means k/d>alpha, equivalently 2^k>3^d.
        if 2 ** k <= 3 ** d:
            continue
        epsilon = k - d * ALPHA
        if best is None or epsilon < best:
            best = epsilon
            gap = 2 ** k - 3 ** d
            witness = chord_irrational_strip_witness(k, d)
            rows.append({
                "weight": d,
                "length": k,
                "gcd": gcd(k, d),
                "epsilon_bits": epsilon,
                "relative_defect": gap / (2 ** k),
                "power_gap": str(gap),
                "power_gap_digits": len(str(gap)),
                "ratio_minus_alpha": k / d - ALPHA,
                "strip_witness": witness,
                "coprime": gcd(k, d) == 1,
                "chord_count": str(comb(k, d) // k) if gcd(k, d) == 1 and comb(k, d) % k == 0 else None,
            })
    return rows


def main():
    start = time.time()
    rows = upper_records_through_weight(210)
    failures = []
    for row in rows:
        if row["strip_witness"] is not None or not row["coprime"] or row["chord_count"] is None:
            failures.append(row)
    out = {
        "schema": "cst-exceptional-upper-record-layers/v1",
        "max_weight": 210,
        "rows": rows,
        "failures": failures,
        "seconds": time.time() - start,
    }
    path = "data/cst-exceptional-upper-record-layers.json"
    open(path, "w").write(json.dumps(out, indent=2) + "\n")
    print(json.dumps({
        "record_count": len(rows),
        "rows": [{k: r[k] for k in ("weight", "length", "epsilon_bits", "relative_defect", "coprime")} for r in rows],
        "failures": len(failures),
    }, indent=2), path)


if __name__ == "__main__":
    main()
