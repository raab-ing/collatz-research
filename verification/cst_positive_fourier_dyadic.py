"""Exact even-frequency dyadic recursion for positive inverse-residue Fourier sums."""

import cmath
import json
import time

from cst_inverse_rotation_law import inverse_residue


def all_positive_words(length):
    words = []

    def rec(bits, weight):
        pos = len(bits) + 1
        for bit in (0, 1):
            nw = weight + bit
            if 3 ** nw >= 2 ** pos:
                nb = bits + [bit]
                if pos == length:
                    words.append(nb)
                else:
                    rec(nb, nw)

    rec([], 0)
    return words


def direct_fourier(length, frequency):
    mod = 1 << length
    return sum(
        cmath.exp(2j * cmath.pi * frequency * inverse_residue(bits) / mod)
        for bits in all_positive_words(length)
    )


def even_frequency_parent_sum(length, c):
    """Right side of S_L(2c), as a multiplicity sum over length L-1."""
    mod = 1 << (length - 1)
    total = 0j
    multiplicity_counts = {0: 0, 1: 0, 2: 0}
    for word in all_positive_words(length - 1):
        weight = sum(word)
        multiplicity = int(3 ** (weight + 1) >= 2 ** length) + int(3 ** weight >= 2 ** length)
        multiplicity_counts[multiplicity] += 1
        if multiplicity:
            total += multiplicity * cmath.exp(2j * cmath.pi * c * inverse_residue(word) / mod)
    return total, multiplicity_counts


def validate(lengths=range(4, 13), frequencies=(1, 2, 3, 5)):
    rows = []
    for length in lengths:
        for c in frequencies:
            lhs = direct_fourier(length, 2 * c)
            rhs, counts = even_frequency_parent_sum(length, c)
            rows.append({
                "length": length,
                "c": c,
                "frequency": 2 * c,
                "abs_difference": abs(lhs - rhs),
                "parent_multiplicity_counts": counts,
            })
    return rows


def main():
    start = time.time()
    rows = validate()
    out = {
        "schema": "cst-positive-fourier-even-recursion/v1",
        "theorem": "S_L(2c) = sum_{V in P_{L-1}} (1[3^(w+1)>=2^L]+1[3^w>=2^L]) exp(2pi i c x_{L-1}(V)/2^(L-1))",
        "rows": rows,
        "max_abs_difference": max(row["abs_difference"] for row in rows),
        "seconds": time.time() - start,
    }
    path = "data/cst-positive-fourier-even-recursion.json"
    open(path, "w").write(json.dumps(out, indent=2) + "\n")
    print(json.dumps({"max_abs_difference": out["max_abs_difference"], "seconds": out["seconds"]}, indent=2), path)


if __name__ == "__main__":
    main()
