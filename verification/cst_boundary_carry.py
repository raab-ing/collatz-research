"""Exact inverse-lift carry recurrence for the mechanical boundary branch.

State recurrence at prefix length t:

    3^{w_t} x_t + q_t = 2^t v_t,
    c_t = b_t xor (v_t mod 2),
    x_{t+1} = x_t + c_t 2^t.

The endpoint update after appending bit b_t is exact:

    b=0:  v_{t+1} = (v_t + c_t 3^{w_t}) / 2
    b=1:  v_{t+1} = (3 v_t + 1 + c_t 3^{w_t+1}) / 2.
"""

import json
import time
from pathlib import Path

from cst_boundary_survivor import boundary_bits, boundary_weight
from cst_chain import correction_of_bits


def inverse_residue_endpoint(bits):
    length = len(bits)
    weight = sum(bits)
    correction = correction_of_bits(bits)
    modulus = 1 << length
    x = (-pow(3 ** weight, -1, modulus) * correction) % modulus
    endpoint = (3 ** weight * x + correction) // modulus
    return x, endpoint, correction


def carry_trace(length):
    """Compute the recurrence directly and cross-check it against inverse residues."""
    bits = boundary_bits(length)
    x = 0
    v = 0
    q = 0
    w = 0
    rows = []
    direct_failures = []

    for t, bit in enumerate(bits):
        endpoint_parity = v & 1
        lift = bit ^ endpoint_parity

        # Direct independent inverse calculation at the current prefix.
        if t > 0:
            xd, vd, qd = inverse_residue_endpoint(bits[:t])
            if (x, v, q) != (xd, vd, qd):
                direct_failures.append({
                    "length": t,
                    "recurrence": [x, v, q],
                    "direct": [xd, vd, qd],
                })

        rows.append({
            "length": t,
            "bit": bit,
            "weight": w,
            "endpoint_parity": endpoint_parity,
            "lift": lift,
            "residue_ratio": x / (1 << t) if t else 0,
            "endpoint_minus_residue": v - x,
        })

        # Append the bit and lift the inverse residue.
        x_new = x + (lift << t)
        if bit:
            q_new = 3 * q + (1 << t)
            w_new = w + 1
            numerator = 3 * v + 1 + lift * (3 ** (w + 1))
        else:
            q_new = q
            w_new = w
            numerator = v + lift * (3 ** w)
        if numerator & 1:
            direct_failures.append({"length": t, "failure": "odd endpoint-update numerator"})
        v_new = numerator // 2

        x, v, q, w = x_new, v_new, q_new, w_new

    return {
        "bits": bits,
        "rows": rows,
        "final": {"x": x, "v": v, "q": q, "w": w},
        "direct_failures": direct_failures,
    }


def memory_terms(length):
    """Return exact normalized-memory summands at one positions.

    For a one at zero-based position j, the normalized memory contribution is
    2^j / 3^w where w=boundary_weight(j+1).  Each term is strictly between
    1/6 and 1/2.
    """
    bits = boundary_bits(length)
    out = []
    for j, bit in enumerate(bits):
        if not bit:
            continue
        w = boundary_weight(j + 1)
        numerator = 1 << j
        denominator = 3 ** w
        value = numerator / denominator
        out.append({
            "position": j,
            "weight_after_bit": w,
            "ratio": value,
            "lower_bound_ok": value > 1 / 6,
            "upper_bound_ok": value < 1 / 2,
        })
    return out


def validate(length=512):
    trace = carry_trace(length)
    terms = memory_terms(length)
    failures = list(trace["direct_failures"])
    failures.extend(t for t in terms if not (t["lower_bound_ok"] and t["upper_bound_ok"]))

    bits = trace["bits"]
    memory_checks = []
    for L in (16, 32, 64, 128, 256, length):
        prefix = bits[:L]
        q = correction_of_bits(prefix)
        w = sum(prefix)
        M = q / (3 ** w)
        memory_checks.append({
            "length": L,
            "weight": w,
            "normalized_memory": M,
            "memory_over_weight": M / w,
            "lower_linear_bound": w / 6,
            "upper_linear_bound": w / 2,
            "linear_bounds_ok": w / 6 < M < w / 2,
        })

    return {
        "schema": "cst-boundary-carry/v1",
        "length": length,
        "trace_failures": failures,
        "memory_checks": memory_checks,
        "first_32_rows": trace["rows"][:32],
        "final": {k: str(v) if isinstance(v, int) and v.bit_length() > 128 else v for k, v in trace["final"].items()},
        "term_count": len(terms),
        "term_min": min(t["ratio"] for t in terms),
        "term_max": max(t["ratio"] for t in terms),
    }


def main():
    start = time.time()
    result = validate()
    result["seconds"] = time.time() - start
    path = Path("data/cst-boundary-carry.json")
    path.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({
        "trace_failures": len(result["trace_failures"]),
        "term_bounds": [result["term_min"], result["term_max"]],
        "path": str(path),
    }, indent=2))


if __name__ == "__main__":
    main()
