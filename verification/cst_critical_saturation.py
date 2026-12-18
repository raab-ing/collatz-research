"""Universal critical-saturation rigidity of positive weight states.

For every coefficient-positive state (r,w), let s be the unique integer with

    2^s < 3^w < 2^(s+1)

and put L=s+1.  Then the conditional critical population F_L(r,w) is exactly
one: the unique critical completion appends only zeros through length s and a
terminal one at length L.
"""

import json
import time
from pathlib import Path

from cst_positive_fourier_weight_state import (
    conditional_critical_count,
    forward_weight_counts,
)


def saturation_parameters(weight):
    if weight < 1:
        raise ValueError("weight must be positive")
    power = 3 ** weight
    s = power.bit_length() - 1
    assert (1 << s) < power < (1 << (s + 1))
    return {
        "weight": weight,
        "parent_length": s,
        "final_length": s + 1,
        "critical_weight": weight + 1,
    }


def validate_state(r, w):
    params = saturation_parameters(w)
    L = params["final_length"]
    F = conditional_critical_count(L, r, w)
    failures = []
    if F != 1:
        failures.append("critical population is not one")
    if not 3 ** w >= 2 ** r:
        failures.append("initial state is not coefficient-positive")
    if not 3 ** w > 2 ** params["parent_length"]:
        failures.append("zero continuation parent not positive")
    if 3 ** w >= 2 ** L:
        failures.append("terminal zero does not cross")
    if not 3 ** (w + 1) > 2 ** L:
        failures.append("terminal one not positive")
    return {
        "prefix_length": r,
        **params,
        "renewal_depth": L - r,
        "critical_population": F,
        "failures": failures,
    }


def audit(max_prefix_length=24):
    rows = []
    failures = []
    for r in range(1, max_prefix_length + 1):
        for w, count in enumerate(forward_weight_counts(r)):
            if not count:
                continue
            row = validate_state(r, w)
            rows.append(row)
            if row["failures"]:
                failures.append(row)
    return {
        "schema": "cst-critical-saturation/v1",
        "theorem": "every positive state has exactly one critical completion at its weight-saturation length",
        "max_prefix_length": max_prefix_length,
        "state_count": len(rows),
        "rows": rows,
        "failures": failures,
        "max_renewal_depth": max(row["renewal_depth"] for row in rows),
    }


def main():
    start = time.time()
    result = audit()
    result["seconds"] = time.time() - start
    path = Path("data/cst-critical-saturation.json")
    path.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({
        "states": result["state_count"],
        "failures": len(result["failures"]),
        "max_renewal_depth": result["max_renewal_depth"],
        "path": str(path),
    }, indent=2))


if __name__ == "__main__":
    main()
