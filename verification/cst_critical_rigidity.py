"""Exact rigid critical cylinders with unique odd-mode populations.

For r>=1 let K(r) be the unique integer with

    2^K < 3^r < 2^(K+1)

and put L=K+1.  The all-one prefix of length r and weight r has exactly one
critical completion at length L: append zeros through length K and then append
the terminal one.  The renewal depth L-r grows linearly in r.
"""

import json
import time
from pathlib import Path

from cst_positive_fourier_conditional import conditional_positive_residue_fourier_mp

from cst_positive_fourier_weight_state import (
    conditional_completion_count,
    conditional_critical_count,
)


def rigid_parameters(r):
    if r < 1:
        raise ValueError("r must be positive")
    power = 3 ** r
    K = power.bit_length() - 1
    # Exact integer checks avoid all floating-point approximation.
    assert (1 << K) < power < (1 << (K + 1))
    L = K + 1
    return {
        "prefix_length": r,
        "prefix_weight": r,
        "parent_length": K,
        "final_length": L,
        "critical_weight": r + 1,
        "renewal_depth": L - r,
        "suffix_zero_length": K - r,
    }


def rigid_word(params):
    r = params["prefix_length"]
    K = params["parent_length"]
    return [1] * r + [0] * (K - r) + [1]


def coefficient_positive_prefix(bits):
    w = 0
    for pos, bit in enumerate(bits, 1):
        w += bit
        if 3 ** w < 2 ** pos:
            return False
    return True


def validate_rigid_row(r):
    params = rigid_parameters(r)
    L = params["final_length"]
    F = conditional_critical_count(L, r, r)
    C = conditional_completion_count(L, r, r)
    word = rigid_word(params)
    failures = []
    if F != 1:
        failures.append("critical population is not one")
    if len(word) != L:
        failures.append("rigid word length mismatch")
    if not coefficient_positive_prefix(word):
        failures.append("rigid word is not coefficient-positive")
    # The terminal zero must cross: weight remains r at final length L.
    if 3 ** r >= 2 ** L:
        failures.append("terminal zero unexpectedly remains positive")
    # The parent all-zero path must be positive through length K.
    if not (3 ** r > 2 ** params["parent_length"]):
        failures.append("all-zero parent is not coefficient-positive")
    return {
        **params,
        "critical_population": F,
        "completion_population": C,
        "rigid_word": "".join(map(str, word)),
        "failures": failures,
    }


def validate_small_fourier(max_r=8, frequencies=(1, 3, 5)):
    rows = []
    failures = []
    for r in range(1, max_r + 1):
        params = rigid_parameters(r)
        L = params["final_length"]
        prefix = tuple([1] * r)
        for a in frequencies:
            value = conditional_positive_residue_fourier_mp(L, prefix, a, precision=90)
            magnitude = abs(value)
            row = {
                "prefix_length": r,
                "final_length": L,
                "frequency": a,
                "coefficient": str(value),
                "magnitude": float(magnitude),
                "distance_from_one": float(abs(magnitude - 1)),
            }
            rows.append(row)
            if row["distance_from_one"] > 1e-24:
                failures.append(row)
    return rows, failures


def audit(max_r=48):
    rows = [validate_rigid_row(r) for r in range(1, max_r + 1)]
    failures = [row for row in rows if row["failures"]]
    fourier_rows, fourier_failures = validate_small_fourier()
    return {
        "schema": "cst-critical-rigidity/v2",
        "theorem": "for K=floor(log2(3^r)) and L=K+1, the all-one length-r cylinder has exactly one critical completion at length L",
        "max_prefix_length": max_r,
        "rows": rows,
        "failures": failures,
        "fourier_rows": fourier_rows,
        "fourier_failures": fourier_failures,
        "max_depth": max(row["renewal_depth"] for row in rows),
    }


def main():
    start = time.time()
    result = audit()
    result["seconds"] = time.time() - start
    path = Path("data/cst-critical-rigidity.json")
    path.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({
        "rows": len(result["rows"]),
        "failures": len(result["failures"]),
        "max_depth": result["max_depth"],
        "path": str(path),
    }, indent=2))


if __name__ == "__main__":
    main()
