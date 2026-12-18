"""Exact critical/completion population ratios on strict upper-record layers."""

import json
import math
import time
from pathlib import Path

from cst_exceptional_layers import upper_records_through_weight
from cst_positive_fourier_weight_state import forward_weight_counts


def strict_record_rows(max_weight=1700):
    return upper_records_through_weight(max_weight)


def audit():
    rows = []
    failures = []
    for rec in strict_record_rows():
        L = int(rec["length"])
        d = int(rec["weight"])
        counts = forward_weight_counts(L - 1)
        F = counts[d] if d < len(counts) else 0
        C = sum(counts)
        chord = int(rec["chord_count"])
        ratio = F / C if C else 0.0
        row = {
            "length": L,
            "crossing_weight": d,
            "critical_population": str(F),
            "completion_population": str(C),
            "critical_over_completion": ratio,
            "sqrt_length_scaled_ratio": ratio * math.sqrt(L),
            "chord_count": str(chord),
            "critical_equals_chord_count": F == chord,
            "gcd": int(rec["gcd"]),
        }
        if F != chord:
            row["failure"] = "critical population differs from rational-Dyck chord count"
            failures.append(row)
        rows.append(row)
    return {
        "schema": "cst-critical-ratio-upper-records/v2",
        "description": "exact critical/completion ratios on strict upper-record layers",
        "rows": rows,
        "failures": failures,
    }


def main():
    start = time.time()
    result = audit()
    result["seconds"] = time.time() - start
    path = Path("data/cst-critical-ratio-upper-records.json")
    path.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({
        "rows": len(result["rows"]),
        "failures": len(result["failures"]),
        "last_ratio": result["rows"][-1]["critical_over_completion"],
        "last_sqrt_scaled": result["rows"][-1]["sqrt_length_scaled_ratio"],
        "path": str(path),
    }, indent=2))


if __name__ == "__main__":
    main()
