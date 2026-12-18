"""Exact audit of the inverse-renewal/divergence bridge inequalities.

This module does not prove the asymptotic bridge theorem.  It validates the
finite algebra used in that theorem on complete small first-crossing layers.
"""

import json
import time
from fractions import Fraction

from cst import iter_admissible_positions, power3, sigma, solution_for_positions
from cst_chain import correction_of_bits, concatenate_class_id
from cst_necklace import bits_from_positions


def audit_layer(n):
    weight = n + 1
    length = sigma(n)
    modulus = 1 << length
    power = power3(weight)
    gap = modulus - power
    inverse_power = pow(power % modulus, -1, modulus)
    threshold = Fraction(weight, 2 ** (length + 1))
    delta = Fraction(gap, modulus)

    count = 0
    failures = []
    max_memory_over_weight = Fraction(0)
    max_roof = Fraction(0)
    min_sharpness_ratio = None
    sample = None

    for positions, q in iter_admissible_positions(n):
        count += 1
        bits = bits_from_positions(positions, length)
        if correction_of_bits(bits) != q:
            failures.append({"n": n, "failure": "correction mismatch", "positions": positions})
            continue
        sol = solution_for_positions(n, positions, q, inverse_power)
        if (power * sol.x + q) != modulus * sol.y:
            failures.append({"n": n, "failure": "affine identity", "positions": positions})
        # Descent margin: y-x=(q-Dx)/2^length.
        if modulus * (sol.y - sol.x) != q - gap * sol.x:
            failures.append({"n": n, "failure": "margin identity", "positions": positions})
        memory = Fraction(q, power)
        if not memory < Fraction(weight, 2):
            failures.append({"n": n, "failure": "memory envelope", "positions": positions, "memory": str(memory)})
        roof = Fraction(q, gap)
        max_roof = max(max_roof, roof)
        max_memory_over_weight = max(max_memory_over_weight, memory / weight)
        ratio = delta / threshold
        min_sharpness_ratio = ratio if min_sharpness_ratio is None else min(min_sharpness_ratio, ratio)

        # Validate the concatenated inverse-lift identity on one deterministic split.
        if sample is None and length >= 4:
            cut = max(1, length // 3)
            prefix, suffix = bits[:cut], bits[cut:]
            xa, ya, qa = correction_of_bits(prefix), None, None
            # Use canonical class ids for the split words.
            def class_id(word):
                l2 = len(word)
                w2 = sum(word)
                q2 = correction_of_bits(word)
                mod2 = 1 << l2
                x2 = (-pow(power3(w2), -1, mod2) * q2) % mod2 or mod2
                y2 = (power3(w2) * x2 + q2) // mod2
                return x2, y2, q2
            xp, yp, qp = class_id(prefix)
            xs, ys, qs = class_id(suffix)
            xc = concatenate_class_id(xp, yp, xs, len(prefix), len(suffix), sum(prefix))
            sample = {
                "length": length,
                "weight": weight,
                "split": len(prefix),
                "concatenated_x": xc,
                "direct_x": sol.x,
                "matches": xc == sol.x,
            }
            if xc != sol.x:
                failures.append({"n": n, "failure": "concatenation lift", "positions": positions})

    return {
        "n": n,
        "length": length,
        "weight": weight,
        "count": count,
        "gap_digits": len(str(gap)),
        "delta": float(delta),
        "zero_lift_threshold": float(threshold),
        "delta_over_zero_lift_threshold": float(delta / threshold),
        "min_sharpness_ratio": float(min_sharpness_ratio) if min_sharpness_ratio is not None else None,
        "zero_lift_forced_by_audit_scale": delta >= threshold,
        "max_memory_over_weight": float(max_memory_over_weight),
        "max_roof": float(max_roof),
        "concatenation_sample": sample,
        "failures": failures[:5],
        "failure_count": len(failures),
    }


def validate(max_n=12):
    rows = []
    failures = []
    for n in range(1, max_n + 1):
        row = audit_layer(n)
        rows.append(row)
        failures.extend(row["failures"])
    return rows, failures


def main():
    start = time.time()
    rows, failures = validate()
    out = {
        "schema": "cst-inverse-bridge-audit/v1",
        "max_n": 12,
        "rows": rows,
        "failures": failures[:20],
        "failure_count": len(failures),
        "seconds": time.time() - start,
    }
    path = "data/cst-inverse-bridge-audit.json"
    open(path, "w").write(json.dumps(out, indent=2) + "\n")
    print(json.dumps({
        "rows": [{k: r[k] for k in ("n", "length", "weight", "count", "delta_over_zero_lift_threshold", "zero_lift_forced_by_audit_scale", "failure_count")} for r in rows],
        "failure_count": len(failures),
        "seconds": out["seconds"],
    }, indent=2), path)


if __name__ == "__main__":
    main()
