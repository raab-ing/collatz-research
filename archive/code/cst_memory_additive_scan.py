"""Additive height-functional form of critical power-of-three memory."""

import cmath
import json
import math
import time
from pathlib import Path

from cst_exceptional_layers import upper_records_through_weight


def positivity_min_weights(n):
    out = []
    for length in range(1, n + 1):
        weight = 0
        while 3 ** weight < 2 ** length:
            weight += 1
        out.append(weight)
    return out


def scan_additive_memory(max_length=2593, shift=3, targets=None):
    if targets is None:
        targets = {
            row["length"]: row["weight"]
            for row in upper_records_through_weight(1700)
            if row["length"] <= max_length
        }
    min_weight = positivity_min_weights(max_length)
    counts = [1.0]
    fourier = [1 + 0j]
    moment1 = [0.0]
    moment2 = [0.0]
    rows = []
    denominator = 3 ** shift

    for t in range(max_length - 1):
        minimum = min_weight[t]
        next_counts = [0.0] * (len(counts) + 1)
        next_fourier = [0j] * (len(counts) + 1)
        next_moment1 = [0.0] * (len(counts) + 1)
        next_moment2 = [0.0] * (len(counts) + 1)
        log_scale = t * math.log(2.0)
        log3 = math.log(3.0)

        for weight in range(len(counts)):
            count = counts[weight]
            if count == 0.0:
                continue
            fsum = fourier[weight]
            sum1 = moment1[weight]
            sum2 = moment2[weight]

            if weight >= minimum:
                next_counts[weight] += count
                next_fourier[weight] += fsum
                next_moment1[weight] += sum1
                next_moment2[weight] += sum2

            new_weight = weight + 1
            if new_weight >= minimum:
                increment = math.exp(log_scale - weight * log3)
                phase = cmath.exp(-2j * math.pi * increment / denominator)
                next_counts[new_weight] += count
                next_fourier[new_weight] += fsum * phase
                next_moment1[new_weight] += sum1 + increment * count
                next_moment2[new_weight] += (
                    sum2 + 2.0 * increment * sum1 + increment * increment * count
                )

        total = sum(next_counts)
        inv_total = 1.0 / total
        counts = [x * inv_total for x in next_counts]
        fourier = [x * inv_total for x in next_fourier]
        moment1 = [x * inv_total for x in next_moment1]
        moment2 = [x * inv_total for x in next_moment2]

        parent_length = t + 1
        length = parent_length + 1
        if length not in targets:
            continue

        weight = targets[length]
        while len(counts) <= weight:
            counts.append(0.0)
            fourier.append(0j)
            moment1.append(0.0)
            moment2.append(0.0)

        count = counts[weight]
        terminal_position = length - 1
        terminal_increment = math.exp(
            terminal_position * math.log(2.0) - weight * math.log(3.0)
        )
        terminal_phase = cmath.exp(-2j * math.pi * terminal_increment / denominator)
        characteristic = (fourier[weight] * terminal_phase) / count if count else 0j
        mean = (moment1[weight] + terminal_increment * count) / count if count else 0.0
        second = (
            moment2[weight]
            + 2.0 * terminal_increment * moment1[weight]
            + terminal_increment * terminal_increment * count
        ) / count if count else 0.0
        rows.append({
            "length": length,
            "crossing_weight": weight,
            "memory_characteristic_real": characteristic.real,
            "memory_characteristic_imag": characteristic.imag,
            "memory_characteristic_abs": abs(characteristic),
            "mean_additive_memory": mean,
            "variance_additive_memory": max(0.0, second - mean * mean),
            "exact_weight_scaled_count": count,
            "terminal_increment": terminal_increment,
        })
    return rows


def brute_additive_memory(length, crossing_weight, shift=3):
    rows = []

    def rec(bits, weight, memory):
        if len(bits) == length - 1:
            if weight == crossing_weight:
                terminal = math.exp(
                    (length - 1) * math.log(2.0) - weight * math.log(3.0)
                )
                rows.append(memory + terminal)
            return
        pos = len(bits)
        for bit in (0, 1):
            new_weight = weight + bit
            if 3 ** new_weight < 2 ** (pos + 1):
                continue
            increment = 0.0
            if bit:
                increment = math.exp(pos * math.log(2.0) - weight * math.log(3.0))
            rec(bits + [bit], new_weight, memory + increment)

    rec([], 0, 0.0)
    mean = sum(rows) / len(rows)
    variance = sum((x - mean) ** 2 for x in rows) / len(rows)
    characteristic = sum(
        cmath.exp(-2j * math.pi * x / (3 ** shift)) for x in rows
    ) / len(rows)
    return {
        "population": len(rows),
        "mean_additive_memory": mean,
        "variance_additive_memory": variance,
        "memory_characteristic_real": characteristic.real,
        "memory_characteristic_imag": characteristic.imag,
        "memory_characteristic_abs": abs(characteristic),
    }


def critical_ratio_reference():
    path = Path("data/cst-critical-ratio-upper-records.json")
    if not path.exists():
        return {}
    data = json.loads(path.read_text())
    return {
        row["length"]: row["critical_over_completion"]
        for row in data["rows"]
    }


def main():
    start = time.time()
    rows = scan_additive_memory()
    failures = []

    brute = brute_additive_memory(27, 17)
    row27 = next(row for row in rows if row["length"] == 27)
    if brute["population"] != 312455:
        failures.append({"error": "unexpected brute population", "population": brute["population"]})
    for key in (
        "mean_additive_memory",
        "variance_additive_memory",
        "memory_characteristic_real",
        "memory_characteristic_imag",
        "memory_characteristic_abs",
    ):
        if abs(brute[key] - row27[key]) > 2e-9:
            failures.append({
                "error": "length-27 brute mismatch",
                "key": key,
                "brute": brute[key],
                "dp": row27[key],
            })

    reference = critical_ratio_reference()
    ratio_failures = []
    for row in rows:
        expected = reference.get(row["length"])
        if expected is None:
            continue
        error = abs(row["exact_weight_scaled_count"] - expected)
        if error > 2e-12:
            ratio_failures.append({
                "length": row["length"],
                "dp": row["exact_weight_scaled_count"],
                "reference": expected,
                "error": error,
            })
    failures.extend(ratio_failures)

    out = {
        "schema": "cst-additive-memory-scan/v1",
        "identity": "for a critical terminal-one word with parent weight d, q/2^k=2^-(k-d alpha)*(q/3^d), and q/3^d=sum 2^t/3^(W_t) over one-positions t with W_t the preceding weight",
        "rows": rows,
        "brute_validation_length27": brute,
        "critical_ratio_validation_failures": ratio_failures,
        "failures": failures,
        "seconds": time.time() - start,
    }
    path = Path("data/cst-additive-memory-scan.json")
    path.write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps({
        "rows": len(rows),
        "failures": len(failures),
        "last_memory_characteristic_abs": rows[-1]["memory_characteristic_abs"],
        "seconds": out["seconds"],
        "path": str(path),
    }, indent=2))


if __name__ == "__main__":
    main()
