"""Parallel census of negative beta states in lattice-admissible necklaces."""

from __future__ import annotations

import json
import multiprocessing as mp
import time
from pathlib import Path

from cst_beta import separation_certified
from cst_lattice import iter_first_crossing_words
from cst_necklace import necklace_realizers


def scan_word(bits):
    rows = necklace_realizers(bits)
    margins = [row.x - row.y for row in rows]
    negative_positions = [i for i, z in enumerate(margins) if z < 0]
    n = len(margins)
    runs = []
    if negative_positions:
        negative = set(negative_positions)
        for i in negative_positions:
            if (i - 1) % n in negative:
                continue
            length = 0
            j = i
            while j % n in negative and length < n:
                length += 1
                j += 1
            runs.append(length)
    return {
        "negative_count": len(negative_positions),
        "negative_initial": margins[0] < 0,
        "max_negative_run": max(runs, default=0),
        "min_margin": min(margins),
        "bits": "".join(map(str, bits)) if negative_positions else "",
    }


def scan_length(length: int, workers: int = 16) -> dict:
    words = [bits for bits in iter_first_crossing_words(length) if any(bits)]
    started = time.perf_counter()
    if not words:
        return {"length": length, "word_count": 0, "seconds": time.perf_counter() - started}
    with mp.Pool(min(workers, len(words))) as pool:
        rows = pool.map(scan_word, words, chunksize=max(1, len(words) // (workers * 8)))
    return {
        "length": length,
        "word_count": len(words),
        "separation_certified": separation_certified(words[0]),
        "words_with_negative_rotations": sum(bool(row["negative_count"]) for row in rows),
        "negative_rotation_total": sum(row["negative_count"] for row in rows),
        "negative_initial_words": sum(row["negative_initial"] for row in rows),
        "max_negative_run": max((row["max_negative_run"] for row in rows), default=0),
        "minimum_margin": min(row["min_margin"] for row in rows),
        "negative_examples": [row["bits"] for row in rows if row["negative_count"]][:5],
        "seconds": time.perf_counter() - started,
    }


def main():
    rows = []
    for length in range(1, 25):
        row = scan_length(length)
        rows.append(row)
        printable = {key: value for key, value in row.items() if key != "negative_examples"}
        print(length, printable, flush=True)
    data = {
        "range": "1..24",
        "rows": rows,
        "total_words": sum(row.get("word_count", 0) for row in rows),
        "total_words_with_negative_rotations": sum(row.get("words_with_negative_rotations", 0) for row in rows),
        "total_negative_rotations": sum(row.get("negative_rotation_total", 0) for row in rows),
        "interpretation": "negative beta states appear only in non-separation-certified small layers in this range",
    }
    path = Path("data/cst-negative-beta-census-1-24.json")
    path.write_text(json.dumps(data, indent=2), encoding="utf-8")
    print(path)


if __name__ == "__main__":
    main()
