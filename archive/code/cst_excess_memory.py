"""Exact boundary-excess decomposition of additive memory.

For prefix length t, let m_t be the minimum positive weight.  Writing
W_t=m_t+E_t makes coefficient positivity equivalent to E_t>=0.  At a one
position t (zero-based position, before the bit is appended),

    H_t = alpha W_t - t
        = alpha E_t + delta_t,
    delta_t = alpha m_t - t,

so exactly

    2^{-H_t} = 3^{-E_t} 2^{-delta_t}.

This file validates that decomposition on small positive paths and records the
rotation/skew-product form of the mechanical boundary.
"""

import json
import math
import time
from itertools import product
from pathlib import Path

ALPHA = math.log2(3.0)


def minimum_weight(length):
    if length == 0:
        return 0
    return math.floor(length / ALPHA) + 1


def boundary_increment(length_before):
    return minimum_weight(length_before + 1) - minimum_weight(length_before)


def positive_bits(length):
    if length == 0:
        yield ()
        return
    for bits in product((0, 1), repeat=length):
        weight = 0
        ok = True
        for pos, bit in enumerate(bits):
            weight += bit
            if 3 ** weight < 2 ** (pos + 1):
                ok = False
                break
        if ok:
            yield bits


def memory_original(bits):
    weight = 0
    total = 0.0
    rows = []
    for pos, bit in enumerate(bits):
        if bit:
            inc = 2.0 ** pos / 3.0 ** weight
            total += inc
            rows.append((pos, weight, inc))
        weight += bit
    return total, rows


def memory_excess(bits):
    total = 0.0
    rows = []
    weight = 0
    for pos, bit in enumerate(bits):
        m = minimum_weight(pos)
        excess = weight - m
        delta = ALPHA * m - pos
        if bit:
            inc = (3.0 ** (-excess)) * (2.0 ** (-delta))
            total += inc
            rows.append({
                "position": pos,
                "minimum_weight": m,
                "weight_before": weight,
                "excess": excess,
                "delta": delta,
                "increment": inc,
            })
        weight += bit
    return total, rows


def rotation_row(t):
    if t == 0:
        return {"length": 0, "minimum_weight": 0, "delta": 0.0, "theta": 0.0}
    x = t / ALPHA
    frac = x - math.floor(x)
    m = math.ceil(x)
    return {
        "length": t,
        "minimum_weight": m,
        "delta": ALPHA * m - t,
        "theta": frac,
        "rotation_formula_delta": ALPHA * (1 - frac),
    }


def main():
    start = time.time()
    failures = []
    checked_paths = 0
    checked_increments = 0
    max_error = 0.0
    for length in range(1, 13):
        for bits in positive_bits(length):
            checked_paths += 1
            original, original_rows = memory_original(bits)
            excess, excess_rows = memory_excess(bits)
            error = abs(original - excess)
            max_error = max(max_error, error)
            if error > 1e-12:
                failures.append({"error": "memory mismatch", "bits": bits, "original": original, "excess": excess})
            weight = 0
            valid_excess = True
            for pos, bit in enumerate(bits):
                if weight - minimum_weight(pos) < 0:
                    valid_excess = False
                weight += bit
            if not valid_excess:
                failures.append({"error": "negative excess on positive path", "bits": bits})
            checked_increments += len(excess_rows)

    boundary_rows = []
    for t in range(1, 1000):
        row = rotation_row(t)
        if abs(row["delta"] - row["rotation_formula_delta"]) > 1e-11:
            failures.append({"error": "rotation formula mismatch", "length": t})
        if not (0.0 < row["delta"] < ALPHA):
            failures.append({"error": "delta outside expected bounds", "length": t, "delta": row["delta"]})
        if t <= 32:
            boundary_rows.append(row)

    increments = [boundary_increment(t) for t in range(64)]
    if any(x not in (0, 1) for x in increments):
        failures.append({"error": "nonbinary boundary increment"})
    if increments[:8] != [1, 1, 0, 1, 1, 0, 1, 1]:
        failures.append({"error": "unexpected initial mechanical boundary increments", "first8": increments[:8]})

    out = {
        "schema": "cst-excess-memory/v1",
        "theorem": "2^{-H_t}=3^{-E_t}2^{-delta_t}, where E_t=W_t-m_t is integer boundary excess and delta_t=alpha m_t-t is the mechanical boundary height",
        "rotation_form": "for t>=1, delta_t=alpha(1-{t/alpha}) and m_t=ceil(t/alpha)",
        "initial_boundary_increments": increments[:32],
        "checked_paths": checked_paths,
        "checked_increments": checked_increments,
        "max_memory_error": max_error,
        "small_boundary_rows": boundary_rows,
        "failures": failures,
        "seconds": time.time() - start,
    }
    path = Path("data/cst-excess-memory.json")
    path.write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps({
        "checked_paths": checked_paths,
        "failures": len(failures),
        "max_memory_error": max_error,
        "path": str(path),
    }, indent=2))


if __name__ == "__main__":
    main()
