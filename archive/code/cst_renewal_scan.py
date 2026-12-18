"""Compare regeneration collapse charge for necklace-minimal and nonminimal words."""

from __future__ import annotations

import json
from pathlib import Path

from cst_cellular import alternating_suffix_length, trailing_ones, valuation2
from cst_lattice import iter_first_crossing_words, terminal_zero_run
from cst_necklace import necklace_realizers


def scan_length(length: int) -> dict:
    groups = {"minimal": [], "nonminimal": []}
    for bits in iter_first_crossing_words(length):
        rows = necklace_realizers(bits)
        row = rows[0]
        xmin = min(r.x for r in rows)
        minimal = row.x == xmin
        endpoint = row.y
        rec = {
            "bits": "".join(map(str, bits)),
            "x": row.x,
            "y": endpoint,
            "margin": row.x - endpoint,
            "terminal_zero_run": terminal_zero_run(bits),
            "endpoint_odd": bool(endpoint & 1),
            "endpoint_v2": valuation2(endpoint),
            "endpoint_trailingones": trailing_ones(endpoint) if endpoint & 1 else 0,
            "endpoint_altsuffix": alternating_suffix_length(endpoint) if endpoint & 1 else 0,
        }
        groups["minimal" if minimal else "nonminimal"].append(rec)
    out = {"length": length}
    for name, rows in groups.items():
        oddrows = [r for r in rows if r["endpoint_odd"]]
        out[name] = {
            "count": len(rows),
            "odd_endpoint_count": len(oddrows),
            "mean_altsuffix": sum(r["endpoint_altsuffix"] for r in oddrows) / len(oddrows) if oddrows else None,
            "max_altsuffix": max((r["endpoint_altsuffix"] for r in oddrows), default=0),
            "mean_v2": sum(r["endpoint_v2"] for r in rows) / len(rows) if rows else None,
            "max_v2": max((r["endpoint_v2"] for r in rows), default=0),
            "top_alt": sorted(oddrows, key=lambda r: r["endpoint_altsuffix"], reverse=True)[:3],
        }
    return out


def run_scan(max_length: int = 16) -> dict:
    rows = [scan_length(k) for k in range(1, max_length + 1)]
    out = {"max_length": max_length, "rows": rows}
    path = Path(f"data/cst-renewal-necklace-scan-1-{max_length}.json")
    path.write_text(json.dumps(out, indent=2), encoding="utf-8")
    return out


if __name__ == "__main__":
    result = run_scan()
    for row in result["rows"]:
        print(row["length"], row["minimal"], row["nonminimal"])
