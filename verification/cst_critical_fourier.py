"""Exact Fourier sums restricted to critical terminal-one words on record layers."""

import cmath
import json
import math
import time
from pathlib import Path

from cst_exceptional_layers import upper_records_through_weight
from cst_inverse_rotation_law import inverse_residue, parity_bits


def big_ratio_mod_power2(rem, length):
    """Approximate rem/2^length safely for huge Python integers."""
    shift = max(0, rem.bit_length() - 53)
    mantissa = rem >> shift
    return math.ldexp(mantissa, shift - length)


def positive_exact_weight_fourier(length, target_weight, frequency):
    """Fourier sum over positive length-`length` words of exact odd weight.

    Positions are zero-based and inverse residues are modulo 2^length.
    """
    mod = 1 << length
    inv3 = [pow(pow(3, -1, mod), i) for i in range(length + 2)]
    dp = [0j] * (length + 1)
    dp[0] = 1 + 0j
    for pos in range(length):
        nd = [0j] * (length + 1)
        npos = pos + 1
        for w, val in enumerate(dp):
            if val == 0:
                continue
            if 3 ** w >= 2 ** npos:
                nd[w] += val
            nw = w + 1
            if 3 ** nw >= 2 ** npos:
                term = (-(1 << pos) * inv3[nw]) % mod
                phase = 2 * cmath.pi * big_ratio_mod_power2((frequency * term) % mod, length)
                nd[nw] += val * cmath.exp(1j * phase)
        dp = nd
    return dp[target_weight]


def critical_record_fourier(length, crossing_weight, frequency):
    """Exact odd-mode Fourier sum over critical terminal-one completions.

    The correct parent population consists of coefficient-positive words of
    length length-1 and exact weight crossing_weight.  Appending the terminal
    one adds a constant inverse-residue term.  That constant changes only the
    overall phase, but it is included for exactness.
    """
    parent_length = length - 1
    mod = 1 << length
    inv3 = [pow(pow(3, -1, mod), i) for i in range(length + 2)]
    dp = [0j] * (length + 1)
    dp[0] = 1 + 0j
    for pos in range(parent_length):
        nd = [0j] * (length + 1)
        npos = pos + 1
        for w, val in enumerate(dp):
            if val == 0:
                continue
            if 3 ** w >= 2 ** npos:
                nd[w] += val
            nw = w + 1
            if 3 ** nw >= 2 ** npos:
                term = (-(1 << pos) * inv3[nw]) % mod
                phase = 2 * cmath.pi * big_ratio_mod_power2((frequency * term) % mod, length)
                nd[nw] += val * cmath.exp(1j * phase)
        dp = nd
    terminal_term = (-(1 << (length - 1)) * inv3[crossing_weight + 1]) % mod
    terminal_phase = 2 * cmath.pi * big_ratio_mod_power2((frequency * terminal_term) % mod, length)
    return cmath.exp(1j * terminal_phase) * dp[crossing_weight]


def brute_critical_fourier(length, crossing_weight, frequency, limit=None):
    """Brute-force check on small lengths.

    Critical terminal-one words are positive length-length words of weight
    crossing_weight+1 whose terminal-zero sibling crosses.
    """
    total = 0j
    count = 0
    rows = []

    def rec(bits, w):
        nonlocal total, count
        pos = len(bits)
        if limit is not None and count >= limit:
            return
        if pos == length:
            if w == crossing_weight + 1 and bits[-1] == 1:
                # parent zero sibling crosses by the strict-record arithmetic
                x = inverse_residue(bits)
                total += cmath.exp(2j * cmath.pi * frequency * x / (1 << length))
                count += 1
                rows.append((bits, x))
            return
        npos = pos + 1
        for bit in (0, 1):
            nw = w + bit
            if 3 ** nw >= 2 ** npos:
                rec(bits + [bit], nw)

    rec([], 0)
    return total, count, rows


def validate_small():
    rows = []
    for rec in upper_records_through_weight(50):
        L = rec["length"]
        d = rec["weight"]
        if L > 18:
            continue
        target = d + 1
        exact = critical_record_fourier(L, d, 1)
        brute, count, _ = brute_critical_fourier(L, d, 1)
        rows.append({
            "length": L,
            "crossing_weight": d,
            "count": count,
            "abs_difference": abs(exact - brute),
        })
    return rows


def audit(max_weight=500, frequency=1):
    validation = validate_small()
    rows = []
    for rec in upper_records_through_weight(max_weight):
        L = rec["length"]
        d = rec["weight"]
        target = d + 1
        value = critical_record_fourier(L, d, frequency)
        F = int(rec["chord_count"])
        rows.append({
            "length": L,
            "crossing_weight": d,
            "frequency": frequency,
            "critical_population": str(F),
            "coefficient": str(value),
            "magnitude": abs(value),
            "critical_normalized": abs(value) / math.sqrt(F),
            "population_normalized": abs(value) / F,
        })
    return {
        "schema": "cst-critical-fourier/v2",
        "validation_rows": validation,
        "validation_failures": [r for r in validation if r["abs_difference"] > 1e-7],
        "rows": rows,
    }


def main():
    start = time.time()
    out = audit()
    out["seconds"] = time.time() - start
    path = Path("data/cst-critical-fourier.json")
    path.write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps({
        "rows": len(out["rows"]),
        "validation_failures": len(out["validation_failures"]),
        "last_critical_normalized": out["rows"][-1]["critical_normalized"],
        "last_population_normalized": out["rows"][-1]["population_normalized"],
        "seconds": out["seconds"],
    }, indent=2))


if __name__ == "__main__":
    main()
