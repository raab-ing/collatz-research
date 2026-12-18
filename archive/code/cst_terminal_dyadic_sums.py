"""Exact ninth-root structure of terminal dyadic carry sums."""

import cmath
import json
import math
import time
from pathlib import Path


def psi_original(s):
    modulus = 2 ** (s + 1)
    inv27 = pow(27, -1, modulus)
    total = 0j
    for g2 in range(1, s):
        numerator = 2 ** s + 3 * 2 ** g2 + 9
        residue = (numerator * inv27) % modulus
        total += cmath.exp(-2j * math.pi * residue / modulus)
    return total / (s - 1)


def inverse_ratio(base, length):
    return pow(base, -1, 2 ** length) / (2 ** length)


def psi_closed(s):
    inner = sum(
        cmath.exp(-2j * math.pi * inverse_ratio(9, m))
        for m in range(2, s + 1)
    )
    outer = cmath.exp(-2j * math.pi * inverse_ratio(3, s + 1))
    return -outer * inner / (s - 1)


def kappa(m):
    return (-pow(2, -m, 9)) % 9


def lambda3(n):
    return 2 if n % 2 == 0 else 1


def inverse_quotient_identity_failures(max_m=80):
    failures = []
    for m in range(1, max_m + 1):
        modulus = 2 ** m
        inv9 = pow(9, -1, modulus)
        k = kappa(m)
        if 9 * inv9 != 1 + k * modulus:
            failures.append({"type": "inverse9 quotient", "m": m})
        if k != [8, 4, 2, 1, 5, 7][m % 6]:
            failures.append({"type": "kappa period", "m": m, "kappa": k})
        inv3 = pow(3, -1, modulus)
        lam = lambda3(m)
        if 3 * inv3 != 1 + lam * modulus:
            failures.append({"type": "inverse3 quotient", "m": m})
    return failures


def main():
    start = time.time()
    failures = inverse_quotient_identity_failures()
    comparisons = []
    for s in range(3, 61):
        original = psi_original(s)
        closed = psi_closed(s)
        error = abs(original - closed)
        comparisons.append({
            "s": s,
            "closed_real": closed.real,
            "closed_imag": closed.imag,
            "closed_abs": abs(closed),
            "scaled_abs": (s - 1) * abs(closed),
            "comparison_error": error,
        })
        if error > 2e-12:
            failures.append({"type": "closed form mismatch", "s": s, "error": error})

    # The kappa values are exactly the six units modulo 9.  Their corresponding
    # primitive ninth roots sum to zero; compare numerically for regression.
    root_period_sum = sum(
        cmath.exp(-2j * math.pi * kappa(2 + j) / 9) for j in range(6)
    )
    if abs(root_period_sum) > 2e-12:
        failures.append({"type": "ninth-root period sum", "value": str(root_period_sum)})

    out = {
        "schema": "cst-terminal-dyadic-sums/v1",
        "theorem": "Psi(s)=-exp(-2pi i*(3^-1 mod 2^(s+1))/2^(s+1))/(s-1) * sum_{m=2}^s exp(-2pi i*(9^-1 mod 2^m)/2^m)",
        "inverse9_quotient": "if kappa_m=-2^-m mod 9 then 9^-1 mod 2^m=(1+kappa_m 2^m)/9, so the normalized inverse is kappa_m/9+1/(9*2^m)",
        "kappa_period": {"0": 8, "1": 4, "2": 2, "3": 1, "4": 5, "5": 7},
        "rows": comparisons,
        "ninth_root_period_sum_abs": abs(root_period_sum),
        "failures": failures,
        "seconds": time.time() - start,
    }
    path = Path("data/cst-terminal-dyadic-sums.json")
    path.write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps({
        "rows": len(comparisons),
        "failures": len(failures),
        "period_sum_abs": abs(root_period_sum),
        "path": str(path),
    }, indent=2))


if __name__ == "__main__":
    main()
