"""Finite modular and interval-arithmetic certificate for endpoint non-cancellation."""

import cmath
import json
import math
import time
from collections import Counter
from pathlib import Path

import mpmath as mp


def interval_pair(value):
    return [mp.nstr(mp.mpf(value.a), 30), mp.nstr(mp.mpf(value.b), 30)]


def endpoint_u(gap, gap_sum):
    return (4 + pow(2, -(gap + 1), 9) + 3 * pow(2, -(gap_sum + 1), 9)) % 9


def endpoint_z(gap, gap_sum):
    direct = (
        pow(2, -1, 27)
        + 3 * pow(2, -(gap + 1), 27)
        + 9 * pow(2, -(gap_sum + 1), 27)
    ) % 27
    assert direct == (2 + 3 * endpoint_u(gap, gap_sum)) % 27
    return direct


def endpoint_vector(gap_sum):
    return sum(
        cmath.exp(2j * math.pi * endpoint_z(gap, gap_sum) / 27)
        for gap in range(1, gap_sum)
    )


def modular_table():
    representatives = {3: 3, 4: 4, 5: 5, 0: 6, 1: 7, 2: 8}
    rows = []
    failures = []
    for residue, gap_sum in representatives.items():
        counts = Counter(endpoint_z(gap, gap_sum) for gap in range(1, gap_sum))
        vector = endpoint_vector(gap_sum)
        mp.iv.dps = 80
        iv = mp.iv
        imag_interval = sum((iv.sin(2 * iv.pi * z / 27) for z in counts.elements()), iv.mpf(0))
        row = {
            "sum_residue_mod6": residue,
            "representative_sum": gap_sum,
            "endpoint_class_counts": {str(k): v for k, v in sorted(counts.items())},
            "vector_real": vector.real,
            "vector_imag": vector.imag,
            "vector_abs": abs(vector),
            "vector_imag_interval": interval_pair(imag_interval),
            "imaginary_sign": "positive" if float(imag_interval.a) > 0 else "negative" if float(imag_interval.b) < 0 else "zero",
        }
        rows.append(row)
    for gap_sum in range(3, 24):
        for start in range(1, 5):
            block = sum(
                cmath.exp(2j * math.pi * endpoint_z(gap, gap_sum) / 27)
                for gap in range(start, start + 6)
            )
            if abs(block) > 1e-10:
                failures.append({"gap_sum": gap_sum, "start": start, "block_sum": [block.real, block.imag]})
        if abs(endpoint_vector(gap_sum + 6) - endpoint_vector(gap_sum)) > 1e-10:
            failures.append({"gap_sum": gap_sum, "error": "six-period failure"})
    return rows, failures


def interval_certificate():
    lower_witness = 3**50 - 2**79
    upper_witness = 2**159 - 3**100
    if lower_witness <= 0 or upper_witness <= 0:
        raise AssertionError("rational alpha enclosure witnesses failed")

    mp.iv.dps = 80
    iv = mp.iv
    alpha = iv.mpf(("1.58", "1.59"))
    rho = 1 / alpha
    q = 1 - rho
    lower_r3 = rho**2 * q * (4 - 2 * alpha) / alpha
    q6 = q**6
    positive_upper = rho**2 * q**4 * (
        6 * q6 / (1 - q6) ** 2 + (6 - alpha) / (1 - q6)
    )
    negative_a3 = -(iv.sin(2 * iv.pi * 17 / 27) + iv.sin(2 * iv.pi * 20 / 27))
    margin = negative_a3 * lower_r3 - positive_upper
    return {
        "alpha_enclosure": interval_pair(alpha),
        "alpha_enclosure_integer_witnesses_positive": [
            lower_witness > 0,
            upper_witness > 0,
        ],
        "lower_r3_interval": interval_pair(lower_r3),
        "positive_imaginary_channel_upper_interval": interval_pair(positive_upper),
        "negative_a3_interval": interval_pair(negative_a3),
        "margin_interval": interval_pair(margin),
        "margin_certified_positive": float(margin.a) > 0,
    }


def main():
    start = time.time()
    rows, modular_failures = modular_table()
    interval = interval_certificate()
    failures = list(modular_failures)
    if not interval["margin_certified_positive"]:
        failures.append({"error": "interval margin is not positive"})
    out = {
        "schema": "cst-endpoint-positivity-certificate/v1",
        "modulo27_residue_rows": rows,
        "interval_certificate": interval,
        "failures": failures,
        "seconds": time.time() - start,
    }
    path = Path("data/cst-endpoint-positivity-certificate.json")
    path.write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps({
        "rows": len(rows),
        "failures": len(failures),
        "margin_certified_positive": interval["margin_certified_positive"],
        "path": str(path),
    }, indent=2))


if __name__ == "__main__":
    main()
