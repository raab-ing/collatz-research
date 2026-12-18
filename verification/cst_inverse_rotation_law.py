"""Exhaustive validation of the modular inverse-residue rotation law."""

import json
import time


def parity_bits(x, length):
    bits = []
    for _ in range(length):
        bit = x & 1
        bits.append(bit)
        x = (3 * x + 1) // 2 if bit else x // 2
    return bits


def correction_weight(bits):
    weight = sum(bits)
    q = 0
    j = 0
    for pos, bit in enumerate(bits):
        if bit:
            q += 3 ** (weight - 1 - j) * (1 << pos)
            j += 1
    return q, weight


def inverse_residue(bits):
    length = len(bits)
    q, weight = correction_weight(bits)
    mod = 1 << length
    return (-q * pow(3, -weight, mod)) % mod


def rotate_left(bits):
    return bits[1:] + bits[:1]


def validate(lengths=range(2, 13)):
    rows = []
    for length in lengths:
        checked = inverse_failures = congruence_failures = 0
        lift_counts = {}
        for seed in range(1 << length):
            bits = parity_bits(seed, length)
            x = inverse_residue(bits)
            checked += 1
            if parity_bits(x, length) != bits:
                inverse_failures += 1
                continue
            rotated = rotate_left(bits)
            xr = inverse_residue(rotated)
            bit = bits[0]
            defect = (2 * xr - (3 ** bit) * x - bit) % (1 << length)
            if defect:
                congruence_failures += 1
            base = ((3 ** bit) * x + bit) // 2 % (1 << (length - 1))
            high = int(xr >= 1 << (length - 1))
            key = f"b{bit}_high{high}"
            lift_counts[key] = lift_counts.get(key, 0) + 1
            if xr % (1 << (length - 1)) != base:
                congruence_failures += 1000000
        rows.append({
            "length": length,
            "checked_seeds": checked,
            "inverse_word_failures": inverse_failures,
            "rotation_congruence_failures": congruence_failures,
            "lift_counts": lift_counts,
        })
    return rows


def main():
    start = time.time()
    rows = validate()
    out = {
        "schema": "cst-inverse-residue-rotation-law/v1",
        "law": "if W has first bit b and inverse residue x=-q3^-w mod 2^L, then the left rotation W' with inverse residue x' satisfies 2x' == 3^b x+b mod 2^L",
        "lengths": [row["length"] for row in rows],
        "rows": rows,
        "total_inverse_word_failures": sum(r["inverse_word_failures"] for r in rows),
        "total_rotation_congruence_failures": sum(r["rotation_congruence_failures"] for r in rows),
        "seconds": time.time() - start,
    }
    path = "data/cst-inverse-residue-rotation-law.json"
    open(path, "w").write(json.dumps(out, indent=2) + "\n")
    print(json.dumps({k: out[k] for k in ["total_inverse_word_failures", "total_rotation_congruence_failures", "seconds"]}, indent=2), path)


if __name__ == "__main__":
    main()
