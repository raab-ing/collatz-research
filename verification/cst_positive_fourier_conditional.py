"""Conditional inverse-residue Fourier sums inside fixed positive prefix cylinders."""

import cmath
import json
import multiprocessing as mpc
import time

import mpmath as mp

from cst_positive_prefix_completion import count_positive_with_prefix


def conditional_positive_residue_fourier_mp(length, prefix, frequency, precision=120):
    """High-precision Fourier sum over positive completions of one fixed prefix.

    The fixed prefix contributes only an overall phase to the sum: inverse
    residue contributions are additive.  Initializing the lattice DP after the
    prefix therefore gives the correct magnitude and the correct sum up to that
    constant phase.  For validation we include the prefix phase exactly.
    """
    mp.mp.dps = precision
    prefix = tuple(prefix)
    r = len(prefix)
    weight0 = sum(prefix)
    mod = 1 << length
    inv3 = [pow(pow(3, -1, mod), i) for i in range(length + 2)]
    # Exact fixed-prefix inverse contribution modulo 2^L.
    fixed = 0
    wi = 0
    for pos, bit in enumerate(prefix):
        if bit:
            wi += 1
            fixed = (fixed - (1 << pos) * inv3[wi]) % mod
    dp = [mp.mpc(0)] * (length + 1)
    dp[weight0] = mp.mpc(1)
    for pos in range(r, length):
        nd = [mp.mpc(0)] * (length + 1)
        for w, val in enumerate(dp):
            if val == 0:
                continue
            posnext = pos + 1
            if 3 ** w >= 2 ** posnext:
                nd[w] += val
            nw = w + 1
            if 3 ** nw >= 2 ** posnext:
                term = (-(1 << pos) * inv3[nw]) % mod
                phase = 2 * mp.pi * mp.mpf((frequency * term) % mod) / mp.mpf(mod)
                nd[nw] += val * mp.exp(mp.j * phase)
        dp = nd
    suffix_sum = sum(dp)
    phase0 = 2 * mp.pi * mp.mpf((frequency * fixed) % mod) / mp.mpf(mod)
    return mp.exp(mp.j * phase0) * suffix_sum


def brute_conditional_fourier(length, prefix, frequency):
    prefix = tuple(prefix)
    mod = 1 << length
    total = 0j

    def rec(pos, weight, positions):
        nonlocal total
        if pos == length:
            x = 0
            for i, alpha in enumerate(positions, 1):
                x = (x - (1 << alpha) * pow(3, -i, mod)) % mod
            total += cmath.exp(2j * cmath.pi * frequency * x / mod)
            return
        for bit in (0, 1):
            if pos < len(prefix) and bit != prefix[pos]:
                continue
            nw = weight + bit
            if 3 ** nw >= 2 ** (pos + 1):
                rec(pos + 1, nw, positions + ([pos] if bit else []))

    rec(0, 0, [])
    return total


def validate_small():
    rows = []
    for length in range(5, 11):
        for prefix in [(1, 1, 0), (1, 1, 1)]:
            if len(prefix) >= length:
                continue
            for frequency in (1, 2, 3):
                exact = brute_conditional_fourier(length, prefix, frequency)
                approx = conditional_positive_residue_fourier_mp(length, prefix, frequency, precision=50)
                rows.append({
                    "length": length,
                    "prefix": "".join(map(str, prefix)),
                    "frequency": frequency,
                    "abs_difference": float(abs(approx - exact)),
                })
    return rows


def one_job(job):
    length, prefix_bits, frequency = job
    prefix = tuple(int(x) for x in prefix_bits)
    value = conditional_positive_residue_fourier_mp(length, prefix, frequency, precision=120)
    count = count_positive_with_prefix(prefix, length)
    return {
        "length": length,
        "prefix": prefix_bits,
        "frequency": frequency,
        "completion_count": str(count),
        "coefficient_real": mp.nstr(mp.re(value), 50),
        "coefficient_imag": mp.nstr(mp.im(value), 50),
        "coefficient_abs": mp.nstr(abs(value), 50),
        "sqrt_completion_scaled": mp.nstr(abs(value) / mp.sqrt(mp.mpf(count)), 50),
        "completion_normalized": mp.nstr(abs(value) / mp.mpf(count), 50),
    }


def main():
    validation = validate_small()
    lengths = [80, 149, 186, 262, 300]
    prefixes = ["110", "111", "1111"]
    frequencies = [1, 2, 3, 4]
    jobs = [(L, p, a) for L in lengths for p in prefixes for a in frequencies]
    start = time.time()
    with mpc.Pool(processes=8) as pool:
        rows = pool.map(one_job, jobs)
    out = {
        "schema": "cst-positive-fourier-conditional/v1",
        "lengths": lengths,
        "prefixes": prefixes,
        "frequencies": frequencies,
        "validation_rows": validation,
        "max_validation_abs_difference": max(r["abs_difference"] for r in validation),
        "rows": rows,
        "seconds": time.time() - start,
    }
    path = "data/cst-positive-fourier-conditional.json"
    open(path, "w").write(json.dumps(out, indent=2) + "\n")
    maxima = {}
    for row in rows:
        key = (row["prefix"], str(row["frequency"]))
        maxima[key] = max(maxima.get(key, 0.0), float(row["sqrt_completion_scaled"]))
    print(json.dumps({
        "max_validation_abs_difference": out["max_validation_abs_difference"],
        "max_sqrt_scaled_by_prefix_frequency": {str(k): v for k, v in maxima.items()},
        "seconds": out["seconds"],
    }, indent=2), path)


if __name__ == "__main__":
    main()
