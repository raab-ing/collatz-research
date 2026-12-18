"""Fixed-prefix completion counts and coarse inverse-residue Fourier modes."""

import cmath
import json
import time

from cst_inverse_rotation_law import inverse_residue
from cst_positive_fourier_dyadic import all_positive_words, direct_fourier


def count_positive_with_prefix(prefix, length):
    prefix = tuple(prefix)
    weight = 0
    for pos, bit in enumerate(prefix, 1):
        weight += bit
        if 3 ** weight < 2 ** pos:
            return 0
    dp = {(len(prefix), weight): 1}
    for pos in range(len(prefix) + 1, length + 1):
        nd = {}
        for (_, w), val in dp.items():
            for bit in (0, 1):
                nw = w + bit
                if 3 ** nw >= 2 ** pos:
                    key = (pos, nw)
                    nd[key] = nd.get(key, 0) + val
        dp = nd
    return sum(dp.values())


def positive_count(length):
    return count_positive_with_prefix((), length)


def coarse_mode_prefix_sum(length, r, c):
    """Sum completion-count Fourier terms for frequency 2^(L-r)c."""
    mod = 1 << r
    total = 0j
    for prefix in all_positive_words(r):
        count = count_positive_with_prefix(prefix, length)
        total += count * cmath.exp(2j * cmath.pi * c * inverse_residue(prefix) / mod)
    return total


def validate_coarse_factorization(lengths=(6, 8, 10), max_r=4):
    rows = []
    for length in lengths:
        for r in range(2, min(max_r, length) + 1):
            for c in (1, 3):
                frequency = (1 << (length - r)) * c
                lhs = direct_fourier(length, frequency)
                rhs = coarse_mode_prefix_sum(length, r, c)
                rows.append({
                    "length": length,
                    "r": r,
                    "c": c,
                    "frequency": frequency,
                    "abs_difference": abs(lhs - rhs),
                })
    return rows


def prefix_bias_rows():
    prefixes = [
        (1, 1), (1, 1, 0), (1, 1, 1),
        (1, 1, 0, 1), (1, 1, 0, 0), (1, 1, 1, 0), (1, 1, 1, 1),
    ]
    rows = []
    for length in (10, 20, 40, 80, 149, 186, 262, 300):
        total = positive_count(length)
        values = {}
        for prefix in prefixes:
            count = count_positive_with_prefix(prefix, length)
            values["".join(map(str, prefix))] = {
                "count": count,
                "fraction": count / total,
            }
        rows.append({
            "length": length,
            "positive_count": total,
            "prefixes": values,
            "ratio_111_to_110": values["111"]["count"] / values["110"]["count"],
            "mod8_mode_fraction_prediction": abs(values["111"]["count"] - values["110"]["count"]) / total,
        })
    return rows


def main():
    start = time.time()
    validation = validate_coarse_factorization()
    rows = prefix_bias_rows()
    out = {
        "schema": "cst-positive-prefix-completion/v1",
        "coarse_factorization": "S_L(2^(L-r)c)=sum_{V in P_r} C_L(V) exp(2pi i c x_r(V)/2^r)",
        "validation_rows": validation,
        "max_validation_abs_difference": max(row["abs_difference"] for row in validation),
        "prefix_bias_rows": rows,
        "seconds": time.time() - start,
    }
    path = "data/cst-positive-prefix-completion.json"
    open(path, "w").write(json.dumps(out, indent=2) + "\n")
    print(json.dumps({
        "max_validation_abs_difference": out["max_validation_abs_difference"],
        "length300_ratio_111_to_110": rows[-1]["ratio_111_to_110"],
        "length300_mod8_mode_fraction": rows[-1]["mod8_mode_fraction_prediction"],
        "seconds": out["seconds"],
    }, indent=2), path)


if __name__ == "__main__":
    main()
