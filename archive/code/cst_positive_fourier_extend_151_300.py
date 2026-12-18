"""Extend high-precision first-crossing Fourier scaling data to length 300."""

import json
import math
import multiprocessing as mpc
import time

import mpmath as mp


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
    return wcrit, dp[wcrit - 1]


def positive_residue_fourier_two_modes(L, precision=160):
    """Return coefficients for frequencies 1 and 3 in one lattice-path DP."""
    mp.mp.dps = precision
    mod = 1 << L
    inv3 = pow(3, -1, mod)
    # Cache the frequency-one phase factor for each one-bit insertion
    # (position, odd index), then cube it for frequency three.
    phase1 = {}
    phase3 = {}
    invpow = [1] * (L + 2)
    for i in range(1, L + 2):
        invpow[i] = (invpow[i - 1] * inv3) % mod
    for pos in range(L):
        for w in range(1, L + 1):
            term = (-(1 << pos) * invpow[w]) % mod
            z = mp.exp(2 * mp.pi * mp.j * mp.mpf(term) / mp.mpf(mod))
            phase1[(pos, w)] = z
            phase3[(pos, w)] = z ** 3

    dp = [(mp.mpc(0), mp.mpc(0))] * (L + 1)
    dp[0] = (mp.mpc(1), mp.mpc(1))
    for pos in range(L):
        nd = [(mp.mpc(0), mp.mpc(0))] * (L + 1)
        length = pos + 1
        for w, (v1, v3) in enumerate(dp):
            if not v1 and not v3:
                continue
            if 3 ** w >= 2 ** length:
                a, b = nd[w]
                nd[w] = (a + v1, b + v3)
            nw = w + 1
            if 3 ** nw >= 2 ** length:
                a, b = nd[nw]
                nd[nw] = (a + v1 * phase1[(pos, nw)], b + v3 * phase3[(pos, nw)])
        dp = nd
    return [sum(x[0] for x in dp), sum(x[1] for x in dp)]


def exact_zero_by_pairing(L):
    alpha = math.log2(3)
    return (L / alpha) % 1 > 1 / alpha


def one_length(L):
    start = time.time()
    wcrit, count = first_crossing_count(L)
    computation_skipped = count == 0
    if computation_skipped:
        mp.mp.dps = 160
        c1, c3 = mp.mpc(0), mp.mpc(0)
    else:
        c1, c3 = positive_residue_fourier_two_modes(L)
    root = math.sqrt(count) if count else 0.0
    rows = []
    for freq, coef in [(1, c1), (3, c3)]:
        magnitude = float(abs(coef))
        rows.append({
            "frequency": freq,
            "magnitude": magnitude,
            "scaled": magnitude / root if root else 0.0,
            "normalized": magnitude / count if count else 0.0,
            "apparent_exact_zero": magnitude < 1e-100,
            "mpc_string": mp.nstr(coef, 30),
        })
    return {
        "length": L,
        "critical_weight": wcrit,
        "first_crossing_count": count,
        "pairing_zero_criterion": exact_zero_by_pairing(L),
        "coefficients": rows,
        "seconds": time.time() - start,
        "computation_skipped_exact_zero": computation_skipped,
    }


def main():
    lengths = list(range(151, 301))
    start = time.time()
    # Lengths are independent.  Eight workers are enough to keep mpmath memory
    # use modest while exploiting the many-core machine.
    with mpc.Pool(processes=16) as pool:
        rows = pool.map(one_length, lengths, chunksize=1)
    out = {
        "schema": "cst-positive-fourier-modes-151-300/v1",
        "precision_digits": 160,
        "frequencies": [1, 3],
        "seconds": time.time() - start,
        "rows": rows,
    }
    nonzero = []
    for row in rows:
        if row["first_crossing_count"]:
            for coef in row["coefficients"]:
                if not coef["apparent_exact_zero"]:
                    nonzero.append((coef["scaled"], row["length"], coef["frequency"]))
    out["summary"] = {
        "nonzero_scaled_max": max(nonzero)[0],
        "nonzero_scaled_max_row": max(nonzero),
        "nonzero_scaled_mean": sum(x[0] for x in nonzero) / len(nonzero),
        "nonzero_coefficient_count": len(nonzero),
    }
    path = "data/cst-positive-fourier-modes-151-300.json"
    open(path, "w").write(json.dumps(out, indent=2) + "\n")
    print(json.dumps(out["summary"], indent=2), "seconds", out["seconds"], path)


if __name__ == "__main__":
    main()
