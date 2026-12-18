"""Position-resolved memory accrual profile of critical scan populations.

Measures A(t) = mean memory increment accrued at position t, for the same
coefficient-positive scan populations as cst_memory_additive_scan. Decides
whether residual accrual concentrates at edges or diffuses through middle.
"""
import json
import math

from cst_exceptional_layers import upper_records_through_weight


def positivity_min_weights(n):
    out = []
    for length in range(1, n + 1):
        weight = 0
        while 3 ** weight < 2 ** length:
            weight += 1
        out.append(weight)
    return out


def scan_accrual(max_length=2593):
    targets = sorted(
        row["length"] for row in upper_records_through_weight(1700)
        if row["length"] <= max_length
    )
    min_weight = positivity_min_weights(max_length)
    counts = [1.0]
    # accrual density per position: normalized mass-weighted increment sum
    accrual = [0.0] * (max_length + 2)
    rows = []

    for t in range(max_length - 1):
        minimum = min_weight[t]
        next_counts = [0.0] * (len(counts) + 1)
        log_scale = t * math.log(2.0)
        log3 = math.log(3.0)
        acc_mass = 0.0

        for weight in range(len(counts)):
            count = counts[weight]
            if count == 0.0:
                continue
            if weight >= minimum:
                next_counts[weight] += count
            new_weight = weight + 1
            if new_weight >= minimum:
                increment = math.exp(log_scale - weight * log3)
                next_counts[new_weight] += count
                acc_mass += increment * count

        total = sum(next_counts)
        inv_total = 1.0 / total
        counts = [x * inv_total for x in next_counts]
        # normalized accrual at this position (position index t+1 in parent coords)
        accrual[t + 1] = acc_mass * inv_total

        parent_length = t + 1
        length = parent_length + 1
        if length in targets:
            rows.append({
                "length": length,
                "profile": list(accrual[: parent_length + 1]),
            })
            print(f"length {length} captured (positions {parent_length})", flush=True)

    json.dump(rows, open("data/cst-accrual-profiles.json", "w"))
    print("saved data/cst-accrual-profiles.json")


if __name__ == "__main__":
    scan_accrual()
