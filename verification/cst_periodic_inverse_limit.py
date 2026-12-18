"""Exact inverse-limit audit for repeated finite parity blocks.

For a block B of length k, weight d, and correction q, the inverse limit of
B^infinity satisfies the affine fixed congruence

    (2^k - 3^d) X = q

in the 2-adic integers.  Since 2^k-3^d is odd, this determines X uniquely.
"""

import json
import time
from pathlib import Path

from cst_chain import correction_of_bits


def block_data(bits):
    return len(bits), sum(bits), correction_of_bits(bits)


def inverse_residue(bits):
    length = len(bits)
    weight = sum(bits)
    modulus = 1 << length
    q = correction_of_bits(bits)
    return (-pow(3 ** weight, -1, modulus) * q) % modulus


def validate_block(bits, repetitions=8):
    k, d, q = block_data(bits)
    delta = (1 << k) - 3 ** d
    repeated = list(bits) * repetitions
    L = len(repeated)
    modulus = 1 << L
    x = inverse_residue(repeated)

    # If delta is nonzero (it always is: one side is even and the other odd),
    # fixed-point compatibility means delta*x-q vanishes modulo 2^L.
    fixed_congruence = (delta * x - q) % modulus
    representative = None
    if delta != 0 and q % delta == 0:
        representative = q // delta

    return {
        "bits": "".join(map(str, bits)),
        "length": k,
        "weight": d,
        "correction": q,
        "delta": delta,
        "supercritical": 3 ** d > 2 ** k,
        "fixed_congruence_residue": fixed_congruence,
        "exact_integral_fixed_point": representative,
        "inverse_realizer_low64": hex(x & ((1 << 64) - 1)),
        "repetitions": repetitions,
    }


def audit(max_length=6, repetitions=8):
    rows = []
    failures = []
    for k in range(1, max_length + 1):
        for mask in range(1, 1 << k):
            bits = [(mask >> i) & 1 for i in range(k)]
            row = validate_block(bits, repetitions)
            rows.append(row)
            if row["fixed_congruence_residue"] != 0:
                failures.append({"block": row["bits"], "residue": row["fixed_congruence_residue"]})
    supercritical_negative = [
        row for row in rows
        if row["supercritical"] and (row["exact_integral_fixed_point"] is None or row["exact_integral_fixed_point"] < 0)
    ]
    positive_supercritical_fixed_points = [
        row for row in rows
        if row["supercritical"] and row["exact_integral_fixed_point"] is not None and row["exact_integral_fixed_point"] > 0
    ]
    return {
        "schema": "cst-periodic-inverse-limit/v1",
        "max_block_length": max_length,
        "repetitions": repetitions,
        "rows": rows,
        "row_count": len(rows),
        "failures": failures,
        "supercritical_negative_or_nonintegral_count": len(supercritical_negative),
        "positive_supercritical_fixed_points": positive_supercritical_fixed_points,
    }


def main():
    start = time.time()
    result = audit()
    result["seconds"] = time.time() - start
    path = Path("data/cst-periodic-inverse-limit.json")
    path.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({
        "rows": result["row_count"],
        "failures": len(result["failures"]),
        "positive_supercritical_fixed_points": len(result["positive_supercritical_fixed_points"]),
        "path": str(path),
    }, indent=2))


if __name__ == "__main__":
    main()
