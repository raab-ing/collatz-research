"""Parallel exact endpoint-residue floor scan using fixed-target decoding."""
import json
import sys
import time
from multiprocessing import Pool

from cst_renewal import target_uplift_candidates


def scan_range(job):
    length, weight, start, stop = job
    hits = []
    for x in range(start, stop):
        rows = target_uplift_candidates(length, weight, x)
        if rows:
            hits.append({
                "x": x,
                "multiplicity": len(rows),
                "bits": ["".join(map(str, row["bits"])) for row in rows],
                "wraps": [row["wrap_quotient"] for row in rows],
            })
    return hits


def scan_floor(length, weight, bound, processes=24, chunk=500):
    jobs = []
    for start in range(1, bound + 1, chunk):
        jobs.append((length, weight, start, min(start + chunk, bound + 1)))
    with Pool(processes=processes) as pool:
        parts = pool.map(scan_range, jobs, chunksize=1)
    hits = [hit for part in parts for hit in part]
    hits.sort(key=lambda row: row["x"])
    return {
        "length": length,
        "weight": weight,
        "bound": bound,
        "hit_count": len(hits),
        "minimum_hit": hits[0] if hits else None,
        "hits": hits,
    }


def main():
    length = int(sys.argv[1])
    weight = int(sys.argv[2])
    bound = int(sys.argv[3])
    started = time.time()
    result = scan_floor(length, weight, bound)
    result["seconds"] = time.time() - started
    print(json.dumps(result))


if __name__ == "__main__":
    main()
