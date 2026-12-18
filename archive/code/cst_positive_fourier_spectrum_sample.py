"""Sample broad Fourier spectra of positive inverse residues at selected lengths."""

import json
import math
import multiprocessing as mpc
import time

import mpmath as mp


def positive_count_and_weight_counts(L):
    dp = [0] * (L + 1)
    dp[0] = 1
    for pos in range(L):
        nd = [0] * (L + 1)
        length = pos + 1
        for w, val in enumerate(dp):
            if not val:
                continue
            if 3 ** w >= 2 ** length:
                nd[w] += val
            if 3 ** (w + 1) >= 2 ** length:
                nd[w + 1] += val
        dp = nd
    return sum(dp), dp[:]


def first_crossing_count(L):
    alpha = math.log2(3)
    wcrit = int(L / alpha) + 1
    dp = [0] * (wcrit + 1)
    dp[0] = 1
    for pos in range(L - 1):
        nd = [0] * (wcrit + 1)
        length = pos + 1
        for w, val in enumerate(dp):
            if not val:
                continue
            if 3 ** w >= 2 ** length:
                nd[w] += val
            if w + 1 <= wcrit and 3 ** (w + 1) >= 2 ** length:
                nd[w + 1] += val
        dp = nd
    return dp[wcrit - 1]


def positive_residue_fourier_one(L, a, precision=160):
    mp.mp.dps = precision
    mod = 1 << L
    inv3 = pow(3, -1, mod)
    invpow = [1] * (L + 2)
    for i in range(1, L + 2):
        invpow[i] = (invpow[i - 1] * inv3) % mod
    # Cache one-bit phases by (position, odd index).
    phase = {}
    for pos in range(L):
        for w in range(1, L + 1):
            term = (-(1 << pos) * invpow[w]) % mod
            reduced = (a * term) % mod
            phase[(pos, w)] = mp.exp(2 * mp.pi * mp.j * mp.mpf(reduced) / mp.mpf(mod))
    dp = [mp.mpc(0)] * (L + 1)
    dp[0] = mp.mpc(1)
    for pos in range(L):
        nd = [mp.mpc(0)] * (L + 1)
        length = pos + 1
        for w, val in enumerate(dp):
            if not val:
                continue
            if 3 ** w >= 2 ** length:
                nd[w] += val
            nw = w + 1
            if 3 ** nw >= 2 ** length:
                nd[nw] += val * phase[(pos, nw)]
        dp = nd
    return sum(dp)


def frequencies_for_length(L):
    vals = {
        "1": 1,
        "2": 2,
        "3": 3,
        "4": 4,
        "5": 5,
        "8": 8,
        "largest_odd_below_half": (1 << (L - 1)) - 1,
        "dyadic_edge_plus_one": (1 << (L - 2)) + 1,
        "large_valuation_three_power": 3 * (1 << max(0, L // 3)),
        "coarse_high_power": 1 << max(0, L - 3),
    }
    return vals


def valuation2(n):
    if n == 0:
        return 999
    v = 0
    while n % 2 == 0:
        n //= 2
        v += 1
    return v


def one_job(job):
    L, label, a = job
    start = time.time()
    z = positive_residue_fourier_one(L, a)
    return {
        "length": L,
        "label": label,
        "frequency": a,
        "frequency_mod": a % (1 << L),
        "valuation2": valuation2(a),
        "magnitude": float(abs(z)),
        "mpc_string": mp.nstr(z, 30),
        "seconds": time.time() - start,
    }


def main():
    lengths = [40, 80, 149, 186, 262, 300]
    jobs = []
    for L in lengths:
        for label, a in frequencies_for_length(L).items():
            jobs.append((L, label, a))
    start = time.time()
    with mpc.Pool(processes=24) as pool:
        coeffs = pool.map(one_job, jobs, chunksize=1)
    rows = []
    for L in lengths:
        A, weight_counts = positive_count_and_weight_counts(L)
        F = first_crossing_count(L)
        row = {
            "length": L,
            "positive_count": A,
            "first_crossing_count": F,
            "weight_counts_nonzero": {str(i): v for i, v in enumerate(weight_counts) if v},
            "coefficients": [],
        }
        sqrtA = math.sqrt(A)
        sqrtF = math.sqrt(F) if F else 0.0
        for c in sorted((z for z in coeffs if z["length"] == L), key=lambda z: z["label"]):
            c = dict(c)
            c["scaled_by_sqrt_positive"] = c["magnitude"] / sqrtA
            c["normalized_by_positive_count"] = c["magnitude"] / A
            c["scaled_by_sqrt_first_crossing"] = c["magnitude"] / sqrtF if sqrtF else None
            row["coefficients"].append(c)
        rows.append(row)
    out = {
        "schema": "cst-positive-fourier-spectrum-sample/v1",
        "precision_digits": 160,
        "lengths": lengths,
        "frequency_labels": list(frequencies_for_length(40).keys()),
        "seconds": time.time() - start,
        "rows": rows,
    }
    path = "data/cst-positive-fourier-spectrum-sample.json"
    open(path, "w").write(json.dumps(out, indent=2) + "\n")
    worst = []
    for row in rows:
        for c in row["coefficients"]:
            worst.append((c["scaled_by_sqrt_positive"], row["length"], c["label"], c["frequency"]))
    print("worst sqrtA-scaled", sorted(worst, reverse=True)[:10])
    print("seconds", out["seconds"], path)


if __name__ == "__main__":
    main()
