"""Parallel exact fixed-target renewal audits using positional decoding."""
import json
import math
import sys
import time
from fractions import Fraction
from multiprocessing import Pool

from cst_renewal import target_uplift_candidates, exact_collision_inverse_seed


def minimal_overcritical_weight(length):
    w = int(length / math.log2(3)) + 1
    while 3 ** w <= 2 ** length:
        w += 1
    while w > 1 and 3 ** (w - 1) > 2 ** length:
        w -= 1
    return w


def scan_length(job):
    length, target, gap = job
    weight = minimal_overcritical_weight(length)
    coefficient = Fraction(3 ** weight, 1 << length)
    excess = coefficient - 1
    if excess >= gap:
        return {"length": length, "weight": weight, "compatible": False, "hits": []}
    rows = []
    for hit in target_uplift_candidates(length, weight, target):
        inverse = exact_collision_inverse_seed(target, coefficient, hit["memory"])
        rows.append({
            "length": length,
            "weight": weight,
            "bits": "".join(map(str, hit["bits"])),
            "inverse_seed": str(inverse),
            "integral_inverse": inverse.denominator == 1,
            "positive_inverse": inverse > 0,
            "smaller_inverse": inverse > 0 and inverse < target,
            "wrap_quotient": hit["wrap_quotient"],
        })
    return {"length": length, "weight": weight, "compatible": True, "hits": rows}


def audit(target, gap, length_limit, processes=24):
    jobs = [(length, target, gap) for length in range(1, length_limit + 1)]
    with Pool(processes=processes) as pool:
        rows = pool.map(scan_length, jobs, chunksize=8)
    compatible = sum(row["compatible"] for row in rows)
    hits = [hit for row in rows for hit in row["hits"]]
    return {
        "target": target,
        "length_limit": length_limit,
        "compatible_scales": compatible,
        "hit_count": len(hits),
        "small_hit_count": sum(hit["smaller_inverse"] for hit in hits),
        "hits": hits,
    }


def main():
    target = int(sys.argv[1]) if len(sys.argv) > 1 else 251
    length_limit = int(sys.argv[2]) if len(sys.argv) > 2 else 3000
    # Default is the normalized gap of the exceptional length-27 target.
    gap = Fraction((1 << 27) - 3 ** 17, 3 ** 17)
    if len(sys.argv) > 3:
        gap = Fraction(sys.argv[3])
    started = time.time()
    result = audit(target, gap, length_limit)
    result["seconds"] = time.time() - started
    print(json.dumps(result))


if __name__ == "__main__":
    main()
