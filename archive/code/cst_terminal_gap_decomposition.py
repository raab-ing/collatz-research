"""Exact terminal backward-gap decomposition on strict upper-record layers."""

import json
import time
from pathlib import Path

from cst_exceptional_layers import upper_records_through_weight
from cst_positive_fourier_weight_state import forward_weight_counts


def decomposition_rows(max_weight=500, lengths=None):
    rows = []
    failures = []
    wanted = set(lengths or [])
    cache = {}
    for rec in upper_records_through_weight(max_weight):
        k = rec["length"]
        d = rec["weight"]
        if wanted and k not in wanted:
            continue
        F = int(rec["chord_count"])
        total = 0
        terms = []
        for s in range(3, k):
            L = k - 1 - s
            w = d - 2
            if L not in cache:
                cache[L] = forward_weight_counts(L)
            arr = cache[L]
            count = arr[w] if 0 <= w < len(arr) else 0
            if count:
                total += (s - 1) * count
                terms.append({"sum": s, "per_ordered_pair_count": str(count)})
        row = {
            "length": k,
            "crossing_weight": d,
            "critical_population": str(F),
            "decomposition_total": str(total),
            "matches": total == F,
            "nonzero_terms": len(terms),
            "first_terms": terms[:12],
        }
        if not row["matches"]:
            failures.append(row)
        rows.append(row)
    return rows, failures


def main():
    start = time.time()
    lengths = [5, 8, 27, 46, 65, 149, 233, 317, 401, 485]
    rows, failures = decomposition_rows(lengths=lengths)
    out = {
        "schema": "cst-terminal-gap-decomposition/v1",
        "theorem": "on a strict upper-record layer, the number of critical words with backward gaps (g1,g2) depends only on s=g1+g2 and equals the positive-prefix count of length k-1-s and weight d-2",
        "rows": rows,
        "failures": failures,
        "seconds": time.time() - start,
    }
    path = Path("data/cst-terminal-gap-decomposition.json")
    path.write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps({"rows": len(rows), "failures": len(failures), "path": str(path), "seconds": out["seconds"]}, indent=2))


if __name__ == "__main__":
    main()
