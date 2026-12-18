"""Reproducible odd-frequency spectrum sample for critical strict-record populations."""

import json
import math
import random
import time
from pathlib import Path

from cst_critical_fourier import critical_record_fourier
from cst_exceptional_layers import upper_records_through_weight


def sample(lengths=(27, 65, 149), samples_per_length=30, seed=149):
    rng = random.Random(seed)
    rows = []
    for rec in upper_records_through_weight(250):
        L = rec["length"]
        if L not in lengths:
            continue
        d = rec["weight"]
        F = int(rec["chord_count"])
        values = []
        for _ in range(samples_per_length):
            a = rng.randrange(1, 1 << (L - 1)) * 2 + 1
            v = critical_record_fourier(L, d, a)
            values.append({
                "frequency": str(a),
                "critical_normalized": abs(v) / math.sqrt(F),
                "population_normalized": abs(v) / F,
            })
        norms = sorted(row["critical_normalized"] for row in values)
        rows.append({
            "length": L,
            "crossing_weight": d,
            "critical_population": str(F),
            "samples": values,
            "min_normalized": norms[0],
            "median_normalized": norms[len(norms) // 2],
            "max_normalized": norms[-1],
            "mean_normalized": sum(norms) / len(norms),
            "fraction_below_0.1": sum(x < 0.1 for x in norms) / len(norms),
        })
    return {
        "schema": "cst-critical-spectrum-sample/v1",
        "seed": seed,
        "samples_per_length": samples_per_length,
        "rows": rows,
    }


def main():
    start = time.time()
    out = sample()
    out["seconds"] = time.time() - start
    path = Path("data/cst-critical-spectrum-sample.json")
    path.write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps({
        "rows": len(out["rows"]),
        "medians": {row["length"]: row["median_normalized"] for row in out["rows"]},
        "seconds": out["seconds"],
    }, indent=2))


if __name__ == "__main__":
    main()
