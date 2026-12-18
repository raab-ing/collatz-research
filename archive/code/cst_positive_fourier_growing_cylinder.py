"""Conditional Fourier cancellation inside growing inverse-residue cylinders."""

import json
import math
import multiprocessing as mpc
import random
import time

import mpmath as mp

from cst_completion_measure import backward_completion_rows, min_positive_weight
from cst_positive_fourier_conditional import conditional_positive_residue_fourier_mp
from cst_positive_prefix_completion import count_positive_with_prefix


def sample_prefix_from_completion_measure(length, prefix_length, seed):
    """Sample a prefix exactly according to finite-L completion masses."""
    rows = backward_completion_rows(length, set(range(prefix_length + 2)))
    rng = random.Random(1000000 * length + 1000 * prefix_length + seed)
    bits = []
    weight = 0
    for pos in range(prefix_length):
        need = min_positive_weight(pos + 1)
        zero = rows[pos + 1][weight] if weight >= need else 0
        one = rows[pos + 1][weight + 1] if weight + 1 >= need else 0
        total = zero + one
        if total == 0:
            raise ValueError("no positive continuation")
        if rng.randrange(total) < zero:
            bits.append(0)
        else:
            bits.append(1)
            weight += 1
    return tuple(bits)


def frequencies_for_remaining(length, prefix_length):
    remaining = length - prefix_length
    mid_odd = (1 << max(1, remaining // 2)) + 1
    return {
        "1": 1,
        "2": 2,
        "3": 3,
        "suffix_mid_odd": mid_odd,
        "suffix_mid_val1": 2 * mid_odd,
    }


def prepare_jobs(lengths=(80, 149, 186, 262, 300), samples=8):
    jobs = []
    metadata = {}
    for L in lengths:
        r = L // 2
        fs = frequencies_for_remaining(L, r)
        for sample in range(samples):
            prefix = sample_prefix_from_completion_measure(L, r, sample)
            key = (L, sample)
            metadata[key] = {
                "length": L,
                "sample": sample,
                "prefix_length": r,
                "prefix_weight": sum(prefix),
                "prefix": "".join(map(str, prefix)),
            }
            for label, frequency in fs.items():
                jobs.append((L, sample, prefix, label, frequency))
    return jobs, metadata


def one_job(job):
    L, sample, prefix, label, frequency = job
    value = conditional_positive_residue_fourier_mp(L, prefix, frequency, precision=120)
    count = count_positive_with_prefix(prefix, L)
    return {
        "length": L,
        "sample": sample,
        "label": label,
        "frequency": frequency,
        "completion_count": str(count),
        "coefficient_abs": mp.nstr(abs(value), 40),
        "sqrt_completion_scaled": mp.nstr(abs(value) / mp.sqrt(mp.mpf(count)), 40),
        "completion_normalized": mp.nstr(abs(value) / mp.mpf(count), 40),
    }


def main():
    lengths = [80, 149, 186, 262, 300]
    start = time.time()
    jobs, metadata = prepare_jobs(lengths)
    with mpc.Pool(processes=12) as pool:
        rows = pool.map(one_job, jobs, chunksize=1)
    for row in rows:
        row.update(metadata[(row["length"], row["sample"])])
    scales = [float(r["sqrt_completion_scaled"]) for r in rows]
    out = {
        "schema": "cst-positive-fourier-growing-cylinder/v1",
        "lengths": lengths,
        "prefix_fraction_of_length": 0.5,
        "samples_per_length": 8,
        "frequency_labels": list(frequencies_for_remaining(80, 40).keys()),
        "sampling": "exact finite-L completion-measure sampling, deterministic seeded RNG",
        "rows": rows,
        "max_sqrt_completion_scaled": max(scales),
        "seconds": time.time() - start,
    }
    path = "data/cst-positive-fourier-growing-cylinder.json"
    open(path, "w").write(json.dumps(out, indent=2) + "\n")
    by_label = {}
    for row in rows:
        by_label.setdefault(row["label"], []).append(float(row["sqrt_completion_scaled"]))
    print(json.dumps({
        "max_sqrt_completion_scaled": out["max_sqrt_completion_scaled"],
        "max_by_label": {k: max(v) for k, v in by_label.items()},
        "mean_by_label": {k: sum(v) / len(v) for k, v in by_label.items()},
        "seconds": out["seconds"],
    }, indent=2), path)


if __name__ == "__main__":
    main()
