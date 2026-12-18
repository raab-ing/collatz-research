"""Exact inverse-lift digit audit for the mechanical boundary branch."""

import json
import time
from pathlib import Path

from cst_boundary_survivor import boundary_bits
from cst_chain import correction_of_bits


def inverse_residue_endpoint(bits):
    L = len(bits)
    w = sum(bits)
    q = correction_of_bits(bits)
    modulus = 1 << L
    x = (-pow(3 ** w, -1, modulus) * q) % modulus
    y = (3 ** w * x + q) // modulus
    return x, y, q


def audit(length=512):
    bits = boundary_bits(length)
    rows = []
    residues = []
    endpoints = []
    for L in range(1, length + 1):
        x, y, q = inverse_residue_endpoint(bits[:L])
        residues.append(x)
        endpoints.append(y)

    digits = []
    failures = []
    # residues[L-1] has precision L.  Extending L -> L+1 contributes bit L.
    for L in range(1, length):
        digit = ((residues[L] - residues[L-1]) >> L) & 1
        digits.append(digit)
        bit = bits[L]
        endpoint_parity = endpoints[L-1] & 1
        if digit != (bit ^ endpoint_parity):
            failures.append({"length": L, "digit": digit, "bit": bit, "endpoint_parity": endpoint_parity})
        if L in (8, 16, 32, 64, 128, 256, 511):
            rows.append({
                "length": L,
                "lift_digit_density": sum(digits) / len(digits),
                "boundary_bit_density": sum(bits[:L]) / L,
                "residue_ratio": residues[L-1] / (1 << L),
                "log2_residue_per_length": (residues[L-1].bit_length() / L),
            })

    zero_runs = []
    start = None
    for i, digit in enumerate(digits + [1]):
        if digit == 0 and start is None:
            start = i
        elif digit == 1 and start is not None:
            zero_runs.append({"start": start, "length": i - start})
            start = None
    longest = max(zero_runs, key=lambda z: z["length"])

    # Binary factor complexity of the observed lift-digit prefix.
    complexity = {}
    for n in (2, 3, 4, 5, 6, 8, 10, 12, 16):
        if len(digits) >= n:
            complexity[str(n)] = len({tuple(digits[i:i+n]) for i in range(len(digits)-n+1)})

    return {
        "schema": "cst-boundary-lift-digits/v1",
        "length": length,
        "digit_count": len(digits),
        "digit_density": sum(digits) / len(digits),
        "boundary_bit_density": sum(bits) / len(bits),
        "rows": rows,
        "longest_zero_run": longest,
        "factor_complexity": complexity,
        "low32_final_residue": hex(residues[-1] & 0xffffffff),
        "xor_law_failures": failures,
        "first_128_digits": "".join(map(str, digits[:128])),
    }


def main():
    start = time.time()
    result = audit()
    result["seconds"] = time.time() - start
    path = Path("data/cst-boundary-lift-digits.json")
    path.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({
        "digit_density": result["digit_density"],
        "longest_zero_run": result["longest_zero_run"],
        "xor_failures": len(result["xor_law_failures"]),
        "path": str(path),
    }, indent=2))


if __name__ == "__main__":
    main()
