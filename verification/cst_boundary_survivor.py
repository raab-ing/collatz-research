"""Exact infinite boundary survivor in the coefficient-positive cylinder tree.

Let beta=1/log_2(3).  The mechanical word with cumulative weight
w_t=ceil(t beta) is coefficient-positive for every prefix.  This is a proof
that the growing-cylinder obstruction tree has infinite paths; such paths
cannot be eliminated by lattice extinction alone.
"""

import json
import math
import time

ALPHA = math.log2(3)
BETA = 1 / ALPHA


def boundary_weight(t):
    """Smallest integer weight strictly above the coefficient boundary.

    Since alpha is irrational, t/log2(3) is never integral for t>0, so ceil is
    also the least positive weight.
    """
    if t <= 0:
        return 0
    return math.ceil(t * BETA)


def boundary_bits(length):
    weights = [boundary_weight(t) for t in range(length + 1)]
    return tuple(weights[t] - weights[t - 1] for t in range(1, length + 1))


def positive(bits):
    w = 0
    for pos, bit in enumerate(bits, 1):
        w += bit
        if 3 ** w < 2 ** pos:
            return False
    return True


def validate(length=20000):
    bits = boundary_bits(length)
    failures = []
    w = 0
    worst_ratio = None
    worst_pos = None
    for pos, bit in enumerate(bits, 1):
        if bit not in (0, 1):
            failures.append({"position": pos, "failure": "nonbinary increment"})
        w += bit
        target = boundary_weight(pos)
        if w != target:
            failures.append({"position": pos, "failure": "weight mismatch", "actual": w, "target": target})
        if 3 ** w < 2 ** pos:
            failures.append({"position": pos, "failure": "coefficient crossed"})
        ratio = 3 ** w / 2 ** pos
        if worst_ratio is None or ratio < worst_ratio:
            worst_ratio = ratio
            worst_pos = pos
    return {
        "length": length,
        "bits_prefix_256": "".join(map(str, bits[:256])),
        "final_weight": sum(bits),
        "expected_final_weight": boundary_weight(length),
        "positive": positive(bits) if length <= 5000 else not failures,
        "minimum_coefficient_ratio": worst_ratio,
        "minimum_ratio_position": worst_pos,
        "failures": failures[:20],
        "failure_count": len(failures),
    }


def main():
    start = time.time()
    row = validate()
    out = {
        "schema": "cst-boundary-survivor/v1",
        "theorem": "the mechanical word with w_t=ceil(t/log2(3)) is coefficient-positive for every positive t",
        "row": row,
        "seconds": time.time() - start,
    }
    path = "data/cst-boundary-survivor.json"
    open(path, "w").write(json.dumps(out, indent=2) + "\n")
    print(json.dumps({k: row[k] for k in ("length", "final_weight", "minimum_coefficient_ratio", "minimum_ratio_position", "failure_count")}, indent=2), path)


if __name__ == "__main__":
    main()
