"""Parallel defect-efficiency frontier scan."""

from __future__ import annotations

import json
import multiprocessing as mp
import time
from pathlib import Path

from cst_christoffel_margin import correction
from cst_inverse_defects import carry_frontier_data, defect_monomials, zero_defect_positions
from cst_lattice import iter_first_crossing_words


def scan_word(bits):
    positions = tuple(i for i, bit in enumerate(bits) if bit)
    d = sum(bits)
    roof = zero_defect_positions(d)
    memloss = (correction(roof) - correction(positions)) / (3**d)
    cf = carry_frontier_data(positions)
    defects = defect_monomials(positions)
    return {
        "bits": "".join(map(str, bits)),
        "memloss": memloss,
        "totaldefect": sum(z[2] for z in defects),
        "cancellation": cf["cancellation"],
        "required": cf["required"],
        "clearance": cf["clearance"],
        "efficiency": cf["cancellation"] / memloss if memloss else 0,
    }


def summarize(rows):
    bins = {}
    for row in rows:
        key = int(row["memloss"] * 2) / 2
        bins.setdefault(key, []).append(row)
    return [
        {
            "memloss_bin": key,
            "count": len(rs),
            "max_cancellation": max(r["cancellation"] for r in rs),
            "min_clearance": min(r["clearance"] for r in rs),
            "max_efficiency": max(r["efficiency"] for r in rs),
            "mean_efficiency": sum(r["efficiency"] for r in rs) / len(rs),
        }
        for key, rs in sorted(bins.items())
    ]


def scan_length(length: int, workers: int = 32):
    started = time.perf_counter()
    words = list(iter_first_crossing_words(length))
    if not words:
        return {"length": length, "count": 0, "summary": [], "seconds": 0}
    with mp.Pool(min(workers, len(words))) as pool:
        rows = pool.map(scan_word, words, chunksize=max(1, len(words) // (workers * 8)))
    return {
        "length": length,
        "count": len(rows),
        "summary": summarize(rows),
        "min_clearance": min(r["clearance"] for r in rows),
        "max_cancellation": max(r["cancellation"] for r in rows),
        "seconds": time.perf_counter() - started,
    }


def main():
    out = []
    for length in (18, 20, 21):
        row = scan_length(length)
        out.append(row)
        print(length, row["count"], row["min_clearance"], row["max_cancellation"], row["seconds"])
    Path("data/cst-defect-efficiency-frontier-18-21.json").write_text(json.dumps(out, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
