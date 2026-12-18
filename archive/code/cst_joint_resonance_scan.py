"""Joint endpoint-memory computation of the strict power-of-three resonance."""

import cmath
import json
import math
import subprocess
import time
from collections import defaultdict
from pathlib import Path

from cst_exceptional_layers import upper_records_through_weight


def endpoint_z(g1, g2):
    return (
        pow(2, -1, 27)
        + 3 * pow(2, -(g1 + 1), 27)
        + 9 * pow(2, -(g1 + g2 + 1), 27)
    ) % 27


def joint_resonance_python(length, crossing_weight):
    alpha = math.log2(3)
    memory_scale = math.exp(-(length - crossing_weight * alpha) * math.log(2.0))
    dp = {(2, 0, 1): (1.0, 1 + 0j)}
    parent_length = length - 1
    log2 = math.log(2.0)
    log3 = math.log(3.0)
    for pos in range(2, parent_length):
        npos = pos + 1
        nd = defaultdict(lambda: (0.0, 0j))
        for (weight, a, b), (count, fsum) in dp.items():
            aa = (a + 1) % 18
            if 3 ** weight >= 2 ** npos:
                old_count, old_sum = nd[(weight, aa, b)]
                nd[(weight, aa, b)] = (old_count + count, old_sum + fsum)
            new_weight = weight + 1
            if new_weight > crossing_weight:
                continue
            if 3 ** new_weight >= 2 ** npos:
                increment = memory_scale * math.exp(pos * log2 - weight * log3)
                phase = cmath.exp(-2j * math.pi * increment / 27.0)
                old_count, old_sum = nd[(new_weight, 0, aa)]
                nd[(new_weight, 0, aa)] = (old_count + count, old_sum + fsum * phase)
        dp = nd
        total = sum(value[0] for value in dp.values())
        inverse = 1.0 / total
        for key in list(dp):
            count, fsum = dp[key]
            dp[key] = (count * inverse, fsum * inverse)

    numerator = 0j
    denominator = 0.0
    terminal_increment = memory_scale * math.exp(
        (length - 1) * math.log(2.0) - crossing_weight * math.log(3.0)
    )
    terminal_memory_phase = cmath.exp(-2j * math.pi * terminal_increment / 27.0)
    for (weight, a, b), (count, fsum) in dp.items():
        if weight != crossing_weight:
            continue
        residue = endpoint_z((a + 1) % 18, b % 18)
        numerator += (
            fsum
            * terminal_memory_phase
            * cmath.exp(2j * math.pi * residue / 27.0)
        )
        denominator += count
    return numerator / denominator


def compile_fast_scan():
    source = Path("cst_joint_endpoint_memory_fast.cpp")
    binary = Path("cst_joint_endpoint_memory_fast.exe")
    if binary.exists() and binary.stat().st_mtime >= source.stat().st_mtime:
        return
    subprocess.run(
        ["g++", "-O3", "-o", str(binary), str(source)],
        check=True,
    )


def joint_resonance_cpp(length, crossing_weight):
    compile_fast_scan()
    alpha = math.log2(3)
    memory_scale = 2.0 ** (-(length - crossing_weight * alpha))
    output = subprocess.check_output(
        [str(Path("cst_joint_endpoint_memory_fast.exe")), str(length), repr(memory_scale)],
        text=True,
    )
    prefix = f"{length} "
    rows = [line.split() for line in output.splitlines() if line.startswith(prefix)]
    if not rows:
        raise RuntimeError(f"no joint scan row for length {length}")
    parts = rows[-1]
    return {
        "magnitude": float(parts[1]),
        "real": float(parts[2]),
        "imag": float(parts[3]),
    }


def strict_targets():
    wanted = {27, 46, 65, 149, 233, 317, 401, 485, 1539, 2593}
    return [
        (row["length"], row["weight"])
        for row in upper_records_through_weight(1700)
        if row["length"] in wanted
    ]


def main():
    start = time.time()
    rows = []
    failures = []

    reference = {}
    reference_path = Path("data/cst-power-three-scan.json")
    if reference_path.exists():
        reference_data = json.loads(reference_path.read_text())
        reference = {
            row["length"]: row["r3_population_normalized"]
            for row in reference_data["rows"]
        }

    python27 = joint_resonance_python(27, 17)
    if abs(abs(python27) - reference.get(27, 0.30493317148905796)) > 2e-10:
        failures.append({
            "error": "python joint validation failure",
            "value": abs(python27),
            "reference": reference.get(27),
        })

    for length, weight in strict_targets():
        value = joint_resonance_cpp(length, weight)
        row = {
            "length": length,
            "crossing_weight": weight,
            "resonance_population_normalized": value["magnitude"],
            "resonance_real": value["real"],
            "resonance_imag": value["imag"],
        }
        rows.append(row)
        expected = reference.get(length)
        if expected is not None and abs(value["magnitude"] - expected) > 2e-10:
            failures.append({
                "error": "cpp joint/direct Fourier mismatch",
                "length": length,
                "value": value["magnitude"],
                "reference": expected,
            })

    out = {
        "schema": "cst-joint-resonance-scan/v1",
        "method": "finite endpoint-gap automaton modulo 18 coupled to the exactly scaled additive memory phase",
        "python_validation_length27": {
            "magnitude": abs(python27),
            "real": python27.real,
            "imag": python27.imag,
        },
        "rows": rows,
        "failures": failures,
        "seconds": time.time() - start,
    }
    path = Path("data/cst-joint-resonance-scan.json")
    path.write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps({
        "rows": len(rows),
        "failures": len(failures),
        "last_resonance": rows[-1]["resonance_population_normalized"],
        "seconds": out["seconds"],
        "path": str(path),
    }, indent=2))


if __name__ == "__main__":
    main()
