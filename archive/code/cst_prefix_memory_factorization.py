"""Exact terminal-gap concatenation factorization of power-of-three resonance."""

import cmath
import json
import math
import time
from pathlib import Path

from cst_exceptional_layers import upper_records_through_weight


def psi(s):
    inner = sum(
        cmath.exp(-2j * math.pi * pow(9, -1, 2 ** m) / (2 ** m))
        for m in range(2, s + 1)
    )
    outer = cmath.exp(-2j * math.pi * pow(3, -1, 2 ** (s + 1)) / (2 ** (s + 1)))
    return -outer * inner / (s - 1)


def factorized_resonance(length, crossing_weight):
    """Compute the exact finite factorization of the shift-three resonance.

    Every critical terminal-one word decomposes uniquely as a positive prefix
    of length length-1-s and weight crossing_weight-2 followed by the terminal
    segment 10^(g2-1)10^(g1-1)1.  This one pass returns the factorized sum,
    exact decomposition population, and per-term data.
    """
    k = length
    d = crossing_weight
    alpha = math.log2(3.0)
    scale = 2.0 ** (-(k - d * alpha))
    max_prefix_length = k - 3
    max_weight = d - 2

    counts = [1.0]
    fourier = [1 + 0j]
    exact = [0] * (max_weight + 1)
    exact[0] = 1
    exact_rows = {0: exact[:]}
    characteristics = {0: {0: 1 + 0j}}
    log2 = math.log(2.0)
    log3 = math.log(3.0)

    for pos in range(max_prefix_length):
        npos = pos + 1
        next_counts = [0.0] * (len(counts) + 1)
        next_fourier = [0j] * (len(counts) + 1)
        next_exact = [0] * (max_weight + 1)
        for weight in range(len(counts)):
            count = counts[weight]
            exact_count = exact[weight] if weight < len(exact) else 0
            if count == 0.0 and exact_count == 0:
                continue
            if 3 ** weight >= 2 ** npos:
                if count:
                    next_counts[weight] += count
                    next_fourier[weight] += fourier[weight]
                if weight <= max_weight:
                    next_exact[weight] += exact_count
            new_weight = weight + 1
            if new_weight <= max_weight and 3 ** new_weight >= 2 ** npos:
                if count:
                    increment = scale * math.exp(pos * log2 - weight * log3)
                    phase = cmath.exp(-2j * math.pi * increment / 27.0)
                    next_counts[new_weight] += count
                    next_fourier[new_weight] += fourier[weight] * phase
                next_exact[new_weight] += exact_count

        counts = next_counts
        fourier = next_fourier
        exact = next_exact
        total = sum(counts)
        if total:
            inverse = 1.0 / total
            counts = [x * inverse for x in counts]
            fourier = [x * inverse for x in fourier]

        exact_rows[npos] = exact[:]
        characteristics[npos] = {}
        for weight in range(min(max_weight, len(counts) - 1) + 1):
            if counts[weight]:
                characteristics[npos][weight] = fourier[weight] / counts[weight]

    population = 0
    terms = []
    for s in range(3, k):
        prefix_length = k - 1 - s
        prefix_weight = d - 2
        count = exact_rows[prefix_length][prefix_weight]
        if count:
            population += (s - 1) * count
            terms.append({
                "gap_sum": s,
                "prefix_length": prefix_length,
                "prefix_weight": prefix_weight,
                "per_pair_count": str(count),
            })

    resonance = 0j
    term_values = []
    for term in terms:
        s = term["gap_sum"]
        prefix_length = term["prefix_length"]
        prefix_weight = term["prefix_weight"]
        count = int(term["per_pair_count"])
        characteristic = characteristics[prefix_length][prefix_weight]
        weight_ratio = count / population
        contribution = (s - 1) * weight_ratio * psi(s) * characteristic
        resonance += contribution
        if s <= 15:
            term_values.append({
                "gap_sum": s,
                "per_pair_ratio": weight_ratio,
                "memory_characteristic_real": characteristic.real,
                "memory_characteristic_imag": characteristic.imag,
                "memory_characteristic_abs": abs(characteristic),
                "contribution_real": contribution.real,
                "contribution_imag": contribution.imag,
            })

    return {
        "resonance": resonance,
        "population": population,
        "terms": terms,
        "first_term_values": term_values,
    }


def main():
    start = time.time()
    reference_scan = json.loads(Path("data/cst-power-three-scan.json").read_text())
    reference = {
        row["length"]: row["r3_population_normalized"]
        for row in reference_scan["rows"]
    }
    joint_path = Path("data/cst-joint-resonance-scan.json")
    joint_reference = {}
    if joint_path.exists():
        joint = json.loads(joint_path.read_text())
        joint_reference = {
            row["length"]: complex(row["resonance_real"], row["resonance_imag"])
            for row in joint["rows"]
        }

    wanted_lengths = {27, 46, 65, 149, 233, 317, 401, 485}
    rows = []
    failures = []
    for rec in upper_records_through_weight(400):
        length = rec["length"]
        if length not in wanted_lengths:
            continue
        d = rec["weight"]
        result = factorized_resonance(length, d)
        z = result["resonance"]
        row = {
            "length": length,
            "crossing_weight": d,
            "decomposition_population": str(result["population"]),
            "resonance_abs": abs(z),
            "resonance_real": z.real,
            "resonance_imag": z.imag,
            "nonzero_gap_sums": len(result["terms"]),
            "first_term_values": result["first_term_values"],
        }
        rows.append(row)
        expected = reference.get(length)
        if expected is None or abs(abs(z) - expected) > 2e-9:
            failures.append({
                "error": "independent resonance magnitude mismatch",
                "length": length,
                "value": abs(z),
                "reference": expected,
            })
        if length in joint_reference:
            complex_error = abs(z - joint_reference[length])
            row["joint_automaton_complex_error"] = complex_error
            if complex_error > 2e-9:
                failures.append({
                    "error": "joint automaton complex mismatch",
                    "length": length,
                    "value": [z.real, z.imag],
                    "reference": [joint_reference[length].real, joint_reference[length].imag],
                    "complex_error": complex_error,
                })

    out = {
        "schema": "cst-prefix-memory-factorization/v1",
        "theorem": "on strict upper-record layers, the shift-three resonance is exactly sum_s (s-1) C^+_{k-1-s}(d-2)/F * Psi(s) * Phi_{k,s}, where Phi is the additive-memory characteristic of the positive prefix",
        "rows": rows,
        "failures": failures,
        "seconds": time.time() - start,
    }
    path = Path("data/cst-prefix-memory-factorization.json")
    path.write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps({
        "rows": len(rows),
        "failures": len(failures),
        "seconds": out["seconds"],
        "path": str(path),
    }, indent=2))


if __name__ == "__main__":
    main()
