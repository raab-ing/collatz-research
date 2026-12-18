"""Finite-horizon h-transformed weight-state transitions for positive lattice paths."""

import json
import math
import multiprocessing as mpc
import time

from cst_completion_measure import backward_completion_rows, min_positive_weight

RHO = 1 / math.log2(3)


def transition_rows(length, positions=(3, 10, 50, 80), max_offset=16):
    needed = set()
    for pos in positions:
        needed.add(pos)
        needed.add(pos + 1)
    rows = backward_completion_rows(length, needed)
    out = []
    for pos in positions:
        critical = min_positive_weight(pos)
        upper = min(pos, critical + max_offset)
        need_next = min_positive_weight(pos + 1)
        for weight in range(critical, upper + 1):
            denominator = rows[pos][weight]
            if denominator == 0:
                continue
            zero_valid = weight >= need_next
            one_valid = weight + 1 >= need_next
            zero_mass = rows[pos + 1][weight] if zero_valid else 0
            one_mass = rows[pos + 1][weight + 1] if one_valid else 0
            exact_sum = zero_mass + one_mass == denominator
            p0 = zero_mass / denominator
            p1 = one_mass / denominator
            out.append({
                "position": pos,
                "weight": weight,
                "critical_offset": weight - critical,
                "lattice_excess": weight - pos / math.log2(3),
                "zero_valid": zero_valid,
                "one_valid": one_valid,
                "p_zero": p0,
                "p_one": p1,
                "exact_mass_consistency": exact_sum,
                "zero_deviation_from_critical_tilt": p0 - (1 - RHO),
            })
    return {"length": length, "rows": out}


def main():
    lengths = [500, 1000, 2000, 3000]
    start = time.time()
    with mpc.Pool(processes=min(4, len(lengths))) as pool:
        rows = pool.map(transition_rows, lengths)
    flat = [x for row in rows for x in row["rows"]]
    out = {
        "schema": "cst-positive-htransition-measure/v1",
        "definition": "q_L(pos,w;b)=F_L(pos+1,w+b)/F_L(pos,w), omitting lattice-invalid children; F_L counts positive suffix completions.",
        "critical_density_rho": RHO,
        "deep_interior_zero_tilt_reference": 1 - RHO,
        "lengths": lengths,
        "rows": rows,
        "transition_count": len(flat),
        "mass_consistency_failures": sum(not x["exact_mass_consistency"] for x in flat),
        "seconds": time.time() - start,
    }
    path = "data/cst-positive-htransition-measure.json"
    open(path, "w").write(json.dumps(out, indent=2) + "\n")
    selected = [
        x for x in rows[-1]["rows"]
        if (x["position"], x["critical_offset"]) in {(50, 0), (50, 5), (50, 10), (80, 0), (80, 10)}
    ]
    print(json.dumps({
        "transition_count": out["transition_count"],
        "mass_consistency_failures": out["mass_consistency_failures"],
        "length3000_selected": selected,
        "seconds": out["seconds"],
    }, indent=2), path)


if __name__ == "__main__":
    main()
