"""Rigorous fixed-point interval enclosure of one inverse-roof quotient.

This mirrors cst_roof_interval_scan.cpp, but computes both lower and upper
memory sums for a single weight.  All arithmetic after mpmath-independent
constant generation is exact integer arithmetic; the committed constants are
parsed from the same generated include file used by the C++ verifier.
"""

import json
import re

FRAC = 63
SCALE = 1 << FRAC
MOD256 = 1 << 256
ALPHA256 = sum(
    int(x, 16) << (64 * i)
    for i, x in enumerate([
        "7be5904d25fa41f7",
        "24f3e6a3a259b040",
        "a00b120a068badd1",
        "95c01a39fbd6879f",
    ])
)


def _parse_constants():
    text = open("cst_roof_interval_constants.inc", encoding="utf-8").read()
    out = {}
    for name in ("POW2NEG_LO", "POW2NEG_HI"):
        match = re.search(name + r"\[65\]=\{0,\n(.*?)\n\};", text, re.S)
        if not match:
            raise ValueError(f"missing {name}")
        vals = [0] + [
            int(x.strip())
            for x in match.group(1).replace("\n", ",").split(",")
            if x.strip()
        ]
        if len(vals) != 65:
            raise ValueError(f"wrong constant count for {name}: {len(vals)-1}")
        out[name] = vals
    return out["POW2NEG_LO"], out["POW2NEG_HI"]


POW2NEG_LO, POW2NEG_HI = _parse_constants()


def mul_interval(a, b):
    """Conservative fixed63 product of positive endpoint intervals."""
    plo = a[0] * b[0]
    phi = a[1] * b[1]
    lo = plo >> FRAC
    hi = (phi >> FRAC) + (1 if phi & (SCALE - 1) else 0)
    return lo, hi


def pow2neg_interval(xlo, xhi):
    """Conservative fixed63 interval for 2^-x on [xlo,xhi]/2^63."""
    lower = [SCALE, SCALE]
    upper = [SCALE, SCALE]
    for bit in range(63):
        s = 63 - bit
        if (xhi >> bit) & 1:
            c = (POW2NEG_LO[s], POW2NEG_HI[s])
            lower = list(mul_interval(tuple(lower), c))
        if (xlo >> bit) & 1:
            c = (POW2NEG_LO[s], POW2NEG_HI[s])
            upper = list(mul_interval(tuple(upper), c))
    return lower[0], upper[1]


def rotation_residue(weight):
    return (ALPHA256 * weight) % MOD256


def fraction_interval63(r):
    x = (r >> 192) >> 1
    lo = x - 2 if x >= 2 else 0
    hi = x + 2
    if hi >= SCALE:
        hi = SCALE - 1
    return lo, hi


def roof_interval(weight):
    """Return exact fixed63 integer endpoint data for q0/D.

    The returned dictionary satisfies

        memory_lo/delta_hi <= q0/D <= memory_hi/delta_lo

    provided the interval implementation specification in the certificate
    artifact holds.  All values are exact integers in common 2^-63 units.
    """
    memory_lo = 0
    memory_hi = 0
    for j in range(weight):
        flo, fhi = fraction_interval63(rotation_residue(j))
        zlo, zhi = pow2neg_interval(flo, fhi)
        memory_lo += zlo // 3
        memory_hi += (zhi + 2) // 3

    r = rotation_residue(weight)
    complement = (MOD256 - r) % MOD256
    glo, ghi = fraction_interval63(complement)
    ulo, uhi = pow2neg_interval(glo, ghi)
    if uhi >= SCALE or ulo == 0:
        raise ValueError("terminal gap too small for fixed63 enclosure")

    # delta=(1-u)/u is decreasing in u.  Round the lower branch down and the
    # upper branch up, all in the common fixed63 scale.
    num_lo = SCALE - uhi
    delta_lo = (num_lo << FRAC) // uhi
    num_hi = SCALE - ulo
    delta_hi = ((num_hi << FRAC) + ulo - 1) // ulo
    if delta_lo == 0:
        raise ValueError("terminal lower gap underflowed fixed63 scale")
    return {
        "weight": weight,
        "memory_lo": memory_lo,
        "memory_hi": memory_hi,
        "delta_lo": delta_lo,
        "delta_hi": delta_hi,
        "lower_real": memory_lo / delta_hi,
        "upper_real": memory_hi / delta_lo,
    }


def exact_roof(weight):
    q = 0
    p3 = 1
    for _ in range(weight):
        q = 3 * q + (1 << (p3.bit_length() - 1))
        p3 *= 3
    denominator = (1 << p3.bit_length()) - p3
    return q / denominator


def validate_small(stop=200):
    bad = []
    worst_lower_error = 0.0
    worst_upper_error = 0.0
    for weight in range(1, stop + 1):
        row = roof_interval(weight)
        exact = exact_roof(weight)
        if not (row["lower_real"] <= exact <= row["upper_real"]):
            bad.append((weight, row["lower_real"], exact, row["upper_real"]))
        worst_lower_error = max(worst_lower_error, exact - row["lower_real"])
        worst_upper_error = max(worst_upper_error, row["upper_real"] - exact)
    return {
        "weight_stop": stop,
        "violations": bad,
        "worst_lower_error": worst_lower_error,
        "worst_upper_error": worst_upper_error,
    }


if __name__ == "__main__":
    import sys

    weight = int(sys.argv[1]) if len(sys.argv) > 1 else 10781274
    row = roof_interval(weight)
    print(json.dumps(row, indent=2))
