"""Finite validation of the positive-path realizer divergence theorem."""

import json
import time

from cst_boundary_survivor import boundary_bits
from cst_chain import correction_of_bits


def inverse_realizer(bits):
    length = len(bits)
    weight = sum(bits)
    modulus = 1 << length
    q = correction_of_bits(bits)
    x = (-pow(3 ** weight, -1, modulus) * q) % modulus or modulus
    y = (3 ** weight * x + q) // modulus
    return x, y, q


def accelerated_step(x):
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def simulate_bits(x, length):
    bits = []
    values = [x]
    for _ in range(length):
        bits.append(x & 1)
        x = accelerated_step(x)
        values.append(x)
    return tuple(bits), values


def validate_positive_prefix(bits):
    x, y, q = inverse_realizer(bits)
    actual, values = simulate_bits(x, len(bits))
    failures = []
    if actual != tuple(bits):
        failures.append("parity bits do not match inverse realizer")
    if values[-1] != y:
        failures.append("endpoint mismatch")
    # For a coefficient-positive prefix beginning with one, every positive-time
    # affine iterate is strictly above x.  Check the exact trajectory.
    strict_positions = []
    for pos in range(1, len(bits) + 1):
        weight = sum(bits[:pos])
        if 3 ** weight >= 2 ** pos and values[pos] > values[0]:
            strict_positions.append(pos)
        elif 3 ** weight >= 2 ** pos:
            failures.append(f"positive affine iterate not strict at {pos}")
    return {
        "length": len(bits),
        "weight": sum(bits),
        "realizer": x,
        "endpoint": y,
        "endpoint_minus_seed": y - x,
        "strict_positive_positions": len(strict_positions),
        "bits_match": actual == tuple(bits),
        "failures": failures,
    }


def main():
    start = time.time()
    rows = []
    failures = []
    bits = boundary_bits(80)
    for L in (5, 10, 20, 40, 80):
        row = validate_positive_prefix(bits[:L])
        rows.append(row)
        failures.extend(row["failures"])
    out = {
        "schema": "cst-positive-path-realizer/v1",
        "rows": rows,
        "failures": failures,
        "seconds": time.time() - start,
    }
    path = "data/cst-positive-path-realizer.json"
    open(path, "w").write(json.dumps(out, indent=2) + "\n")
    print(json.dumps(rows, indent=2), path)


if __name__ == "__main__":
    main()
