"""Strict-layer power-of-three resonance scan."""

import json
import math
import time
from pathlib import Path

from cst_critical_fourier import critical_record_fourier
from cst_exceptional_layers import upper_records_through_weight


def main():
    start = time.time()
    rows = []
    for rec in upper_records_through_weight(500):
        length = rec["length"]
        d = rec["weight"]
        if length not in (5, 8, 27, 46, 65, 149, 233, 317, 401, 485):
            continue
        F = int(rec["chord_count"])
        row = {
            "length": length,
            "crossing_weight": d,
            "critical_population": str(F),
        }
        for shift in (2, 3, 4):
            exponent = d + 1 - shift
            frequency = pow(3, exponent, 1 << length)
            value = critical_record_fourier(length, d, frequency)
            row[f"r{shift}_population_normalized"] = abs(value) / F
            row[f"r{shift}_critical_normalized"] = abs(value) / math.sqrt(F)
        rows.append(row)
    out = {
        "schema": "cst-power-three-scan/v1",
        "rows": rows,
        "seconds": time.time() - start,
    }
    path = Path("data/cst-power-three-scan.json")
    path.write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps({"rows": len(rows), "path": str(path), "seconds": out["seconds"]}, indent=2))


if __name__ == "__main__":
    main()
