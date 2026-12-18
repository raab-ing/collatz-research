"""Parallel exact scan of normalized cyclic margins on lattice-admissible words."""

from __future__ import annotations

import json
import multiprocessing as mp
import time
from pathlib import Path

from cst import power3
from cst_lattice import iter_first_crossing_words
from cst_necklace import necklace_realizers


def scan_word(bits):
    rows = necklace_realizers(bits)
    gap = (1 << len(bits)) - power3(sum(bits))
    margins = [row.x - row.y for row in rows]
    max_margin = max(margins)
    min_margin = min(margins)
    return {
        "bits": "".join(map(str, bits)),
        "max_margin": max_margin,
        "min_margin": min_margin,
        "max_ratio": max_margin / gap,
        "min_ratio": min_margin / gap,
        "negative_initial": margins[0] < 0,
        "exceeds_gap": max_margin >= gap,
        "below_minus_gap": min_margin <= -gap,
    }


def scan_length(length: int, workers: int = 48) -> dict:
    started = time.perf_counter()
    words = [bits for bits in iter_first_crossing_words(length) if any(bits)]
    if not words:
        return {
            "length": length,
            "count": 0,
            "seconds": time.perf_counter() - started,
        }
    with mp.Pool(min(workers, len(words))) as pool:
        rows = pool.map(scan_word, words, chunksize=max(1, len(words) // (workers * 8)))
    best_max = max(rows, key=lambda r: r["max_ratio"])
    best_min = min(rows, key=lambda r: r["min_ratio"])
    return {
        "length": length,
        "count": len(rows),
        "negative_initial_count": sum(r["negative_initial"] for r in rows),
        "exceeds_gap_count": sum(r["exceeds_gap"] for r in rows),
        "below_minus_gap_count": sum(r["below_minus_gap"] for r in rows),
        "max_ratio": best_max["max_ratio"],
        "max_ratio_bits": best_max["bits"],
        "min_ratio": best_min["min_ratio"],
        "min_ratio_bits": best_min["bits"],
        "seconds": time.perf_counter() - started,
    }


def run_audit(max_length: int = 21, workers: int = 48):
    rows = []
    for length in range(1, max_length + 1):
        row = scan_length(length, workers)
        rows.append(row)
        print(length, row)
    out = {
        "max_length": max_length,
        "workers": workers,
        "rows": rows,
        "negative_initial_total": sum(r.get("negative_initial_count", 0) for r in rows),
        "exceeds_gap_total": sum(r.get("exceeds_gap_count", 0) for r in rows),
        "below_minus_gap_total": sum(r.get("below_minus_gap_count", 0) for r in rows),
    }
    path = Path(f"data/cst-normalized-margin-bound-1-{max_length}.json")
    path.write_text(json.dumps(out, indent=2), encoding="utf-8")
    print(path)
    return out


if __name__ == "__main__":
    run_audit()
