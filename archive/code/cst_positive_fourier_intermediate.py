"""Length-scaling intermediate Fourier frequencies for positive inverse residues."""

import json
import math
import multiprocessing as mpc
import time

from cst_positive_fourier_spectrum_sample import (
    first_crossing_count,
    positive_count_and_weight_counts,
    positive_residue_fourier_one,
    valuation2,
)


def intermediate_frequencies(L):
    half_odd = (1 << (L // 2)) + 1  # already odd for L//2 >= 1
    density_exp = math.ceil(0.95 * L)
    density_odd = (1 << density_exp) + 1
    return {
        "mid_odd": half_odd,
        "mid_val1": 2 * half_odd,
        "mid_val2": 4 * half_odd,
        "quarter_val_three": 3 * (1 << (L // 4)),
        "third_val_three": 3 * (1 << (L // 3)),
        "density_scale_odd": density_odd,
        "density_scale_val1": 2 * density_odd,
    }


def one_job(job):
    L, label, a = job
    z = positive_residue_fourier_one(L, a)
    return {
        "length": L,
        "label": label,
        "frequency": a,
        "frequency_mod": a % (1 << L),
        "valuation2": valuation2(a),
        "magnitude": float(abs(z)),
        "mpc_string": str(z),
    }


def main():
    lengths = [40, 80, 149, 186, 262, 300]
    jobs = []
    for L in lengths:
        for label, a in intermediate_frequencies(L).items():
            jobs.append((L, label, a))
    start = time.time()
    with mpc.Pool(processes=24) as pool:
        coeffs = pool.map(one_job, jobs, chunksize=1)
    rows = []
    for L in lengths:
        A, _ = positive_count_and_weight_counts(L)
        F = first_crossing_count(L)
        sqrtA = math.sqrt(A)
        sqrtF = math.sqrt(F) if F else 0.0
        cs = []
        for c in sorted((z for z in coeffs if z["length"] == L), key=lambda z: z["label"]):
            c = dict(c)
            c["scaled_by_sqrt_positive"] = c["magnitude"] / sqrtA
            c["normalized_by_positive_count"] = c["magnitude"] / A
            c["scaled_by_sqrt_first_crossing"] = c["magnitude"] / sqrtF if sqrtF else None
            cs.append(c)
        rows.append({"length": L, "positive_count": A, "first_crossing_count": F, "coefficients": cs})
    out = {
        "schema": "cst-positive-fourier-intermediate/v1",
        "lengths": lengths,
        "frequency_labels": list(intermediate_frequencies(40).keys()),
        "rows": rows,
        "seconds": time.time() - start,
    }
    path = "data/cst-positive-fourier-intermediate.json"
    open(path, "w").write(json.dumps(out, indent=2) + "\n")
    summary = {}
    for row in rows:
        for c in row["coefficients"]:
            key = c["label"]
            summary.setdefault(key, []).append((row["length"], c["scaled_by_sqrt_positive"], c["normalized_by_positive_count"]))
    print(json.dumps({"summary": summary, "seconds": out["seconds"]}, indent=2), path)


if __name__ == "__main__":
    main()
