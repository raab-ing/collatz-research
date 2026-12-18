"""Extract extremal low-clearance words on large populated layers."""

import json
import multiprocessing as mp
from pathlib import Path

from cst_efficiency_scan import scan_word
from cst_lattice import iter_first_crossing_words


def scan_extremes(length, workers=32):
    words = list(iter_first_crossing_words(length))
    with mp.Pool(workers) as pool:
        rows = pool.map(scan_word, words, chunksize=max(1, len(words) // 256))
    rows.sort(key=lambda r: (r["clearance"], -r["cancellation"]))
    return rows[:30]


def main():
    out = {}
    for length in (18, 20, 21, 23, 24):
        rows = scan_extremes(length)
        out[str(length)] = rows
        print("length", length)
        for row in rows[:5]:
            print(row["bits"], "clear", row["clearance"], "cancel", row["cancellation"], "required", row["required"], "memloss", row["memloss"], "defect", row["totaldefect"])
    Path("data/cst-frontier-extremes-18-24.json").write_text(json.dumps(out, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
