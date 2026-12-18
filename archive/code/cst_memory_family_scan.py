"""Large-scale numerical scan of marginal prefix memory characteristics.

This is exploratory numerical evidence, not a proof certificate.  Positivity
thresholds are checked exactly on an initial validation range, while the large
scan uses double-precision lattice locators and Fourier weights.
"""

import cmath
import csv
import json
import math
import subprocess
import time
from pathlib import Path

ALPHA = math.log2(3.0)


def lightweight_upper_records(max_weight=10000, max_length=15241):
    rows = []
    best = None
    for weight in range(1, max_weight + 1):
        length = math.ceil(weight * ALPHA)
        if length <= weight * ALPHA:
            length += 1
        epsilon = length - weight * ALPHA
        if best is None or epsilon < best:
            best = epsilon
            rows.append({"weight": weight, "length": length, "epsilon_bits": epsilon})
    return [row for row in rows if row["length"] <= max_length]


def write_scan_input(path, records):
    max_len = max(row["length"] for row in records) + 2
    max_weight = max(row["weight"] for row in records) + 2
    # Positivity is 3^w >= 2^n, equivalently w >= n/alpha.  Equality is
    # impossible for positive n, so floor(n/alpha)+1 is the sharp threshold.
    min_weight = [math.floor(n / ALPHA) + 1 for n in range(max_len + 2)]
    with open(path, "w") as f:
        f.write(f"{max_len} {max_weight}\n")
        f.write(" ".join(map(str, min_weight)) + "\n")
        f.write(f"{len(records)}\n")
        for row in records:
            f.write(f"{row['length']} {row['weight']}\n")
    return max_len, max_weight, min_weight


def validate_small_exact(records, min_weight):
    failures = []
    for n in range(1, 1001):
        exact = 0
        while 3 ** exact < 2 ** n:
            exact += 1
        if min_weight[n] != exact:
            failures.append({"error": "positivity threshold mismatch", "length": n})
    for row in records:
        if row["weight"] > 400:
            continue
        k, d = row["length"], row["weight"]
        if not (2 ** k > 3 ** d and 2 ** (k - 1) < 3 ** d):
            failures.append({"error": "upper record power ordering failure", "length": k, "weight": d})
    return failures


def python_memory_char(length, target_weight):
    counts = [1.0]
    fourier = [1 + 0j]
    log2 = math.log(2.0)
    log3 = math.log(3.0)
    for pos in range(length):
        npos = pos + 1
        minimum = math.floor(npos / ALPHA) + 1
        next_counts = [0.0] * (len(counts) + 1)
        next_fourier = [0j] * (len(counts) + 1)
        for weight, count in enumerate(counts):
            if count == 0.0:
                continue
            if weight >= minimum:
                next_counts[weight] += count
                next_fourier[weight] += fourier[weight]
            new_weight = weight + 1
            if new_weight >= minimum:
                increment = math.exp(pos * log2 - weight * log3)
                phase = cmath.exp(-2j * math.pi * increment / 27.0)
                next_counts[new_weight] += count
                next_fourier[new_weight] += fourier[weight] * phase
        total = sum(next_counts)
        inverse = 1.0 / total
        counts = [x * inverse for x in next_counts]
        fourier = [x * inverse for x in next_fourier]
    return fourier[target_weight] / counts[target_weight]


def main():
    start = time.time()
    records = lightweight_upper_records()
    input_path = Path("data/memory-family-input.txt")
    max_len, max_weight, min_weight = write_scan_input(input_path, records)
    failures = validate_small_exact(records, min_weight)

    source = Path("cst_memory_family_scan.cpp")
    executable = Path("cst_memory_family_scan_og.exe")
    if source.exists():
        subprocess.run(["g++", "-Og", "-o", str(executable), str(source)], check=True)
    csv_path = Path("data/cst-memory-family-scan.csv")
    subprocess.run([str(executable), str(input_path), str(csv_path)], check=True)

    rows = []
    with open(csv_path) as f:
        for raw in csv.DictReader(f):
            try:
                row = {
                    key: (int(value) if key in ("length", "gap_sum", "prefix_length", "prefix_weight") else float(value))
                    for key, value in raw.items()
                }
            except ValueError:
                continue
            if row["length"] >= 27 and row["exact_weight_probability"] > 0:
                rows.append(row)

    # Independent small-scale Python validation in the same natural scaling.
    validation_rows = []
    lookup = {(row["length"], row["gap_sum"]): row for row in rows}
    record_map = {row["length"]: row["weight"] for row in records}
    for length in (149, 485):
        if length not in record_map:
            continue
        target_weight = record_map[length] - 2
        for gap_sum in (3, 4, 5, 10):
            prefix_length = length - 1 - gap_sum
            reference = python_memory_char(prefix_length, target_weight)
            scan = lookup[(length, gap_sum)]
            scan_value = complex(scan["char_real"], scan["char_imag"])
            error = abs(scan_value - reference)
            validation_rows.append({
                "length": length,
                "gap_sum": gap_sum,
                "python_abs": abs(reference),
                "scan_abs": abs(scan_value),
                "complex_error": error,
            })
            if error > 2e-11:
                failures.append({
                    "error": "python/cpp memory characteristic mismatch",
                    "length": length,
                    "gap_sum": gap_sum,
                    "complex_error": error,
                })

    summaries = []
    for gap_sum in (3, 4, 5, 6, 10, 15, 20, 30):
        trajectory = [row for row in rows if row["gap_sum"] == gap_sum]
        if not trajectory:
            continue
        selected = []
        for wanted in (485, 1539, 2593, 4701, 15241):
            row = next((x for x in trajectory if x["length"] == wanted), None)
            if row:
                selected.append({
                    "length": wanted,
                    "char_abs": row["char_abs"],
                    "phase_over_pi": row["phase_over_pi"],
                })
        last_two = trajectory[-2:]
        summaries.append({
            "gap_sum": gap_sum,
            "selected": selected,
            "last_increment_abs": last_two[1]["char_abs"] - last_two[0]["char_abs"],
            "last_increment_phase_over_pi": last_two[1]["phase_over_pi"] - last_two[0]["phase_over_pi"],
        })

    out = {
        "schema": "cst-memory-family-scan/v1",
        "warning": "numerical dynamic-programming evidence only; not an interval certificate",
        "max_length": max_len,
        "max_weight": max_weight,
        "valid_rows": len(rows),
        "validation_rows": validation_rows,
        "summaries": summaries,
        "csv_path": str(csv_path),
        "failures": failures,
        "seconds": time.time() - start,
    }
    path = Path("data/cst-memory-family-scan.json")
    path.write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps({
        "valid_rows": len(rows),
        "failures": len(failures),
        "seconds": out["seconds"],
        "path": str(path),
    }, indent=2))


if __name__ == "__main__":
    main()
