"""Validation of the exact power-of-three inverse-residue resonance identity."""

import cmath
import json
import math
import time
from collections import Counter
from fractions import Fraction
from pathlib import Path

from cst_inverse_rotation_law import correction_weight, inverse_residue


def terminal_words(length, target_weight):
    words = []

    def rec(bits, weight):
        pos = len(bits)
        if pos == length:
            if weight == target_weight and bits[-1] == 1:
                words.append(bits)
            return
        for bit in (0, 1):
            nw = weight + bit
            if 3 ** nw >= 2 ** (pos + 1):
                rec(bits + [bit], nw)

    rec([], 0)
    return words


def validate(length=27, target_weight=18, shift=3):
    modulus = 1 << length
    frequency = pow(3, target_weight - shift, modulus)
    words = terminal_words(length, target_weight)
    direct = 0j
    decomposed = 0j
    endpoint_counts = Counter()
    memory_min = None
    memory_max = None
    termwise_max_error = 0.0

    for bits in words:
        q, weight = correction_weight(bits)
        x = inverse_residue(bits)
        numerator = 3 ** weight * x + q
        endpoint, rem = divmod(numerator, modulus)
        assert rem == 0
        endpoint_counts[endpoint % (3 ** shift)] += 1
        memory = Fraction(q, modulus)
        memory_value = float(memory)
        memory_min = memory_value if memory_min is None else min(memory_min, memory_value)
        memory_max = memory_value if memory_max is None else max(memory_max, memory_value)

        direct_phase = cmath.exp(2j * math.pi * frequency * x / modulus)
        decomposed_phase = cmath.exp(
            2j * math.pi * (Fraction(endpoint, 3 ** shift) - memory / (3 ** shift))
        )
        direct += direct_phase
        decomposed += decomposed_phase
        termwise_max_error = max(termwise_max_error, abs(direct_phase - decomposed_phase))

    population = len(words)
    return {
        "length": length,
        "target_weight": target_weight,
        "shift": shift,
        "frequency": frequency,
        "frequency_over_modulus": frequency / modulus,
        "population": population,
        "termwise_max_error": termwise_max_error,
        "direct_population_normalized": abs(direct) / population,
        "direct_critical_normalized": abs(direct) / math.sqrt(population),
        "decomposed_population_normalized": abs(decomposed) / population,
        "aggregate_difference": abs(direct - decomposed),
        "memory_min": memory_min,
        "memory_max": memory_max,
        "memory_width_over_3_shift": (memory_max - memory_min) / (3 ** shift),
        "endpoint_mod_counts": {str(k): v for k, v in sorted(endpoint_counts.items())},
    }


def main():
    start = time.time()
    row = validate()
    failures = []
    if row["termwise_max_error"] > 1e-6:
        failures.append("termwise identity failure")
    if row["aggregate_difference"] > max(1e-5, row["population"] * 2e-8):
        failures.append("aggregate identity failure")
    out = {
        "schema": "cst-power-three-resonance/v1",
        "identity": "if 3^w x+q=2^k z and a=3^(w-r), then a x/2^k = z/3^r-q/(3^r 2^k)",
        "rows": [row],
        "failures": failures,
        "seconds": time.time() - start,
    }
    path = Path("data/cst-power-three-resonance.json")
    path.write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps({
        "failures": failures,
        "population_normalized": row["direct_population_normalized"],
        "critical_normalized": row["direct_critical_normalized"],
        "memory_width_over_3_shift": row["memory_width_over_3_shift"],
        "path": str(path),
    }, indent=2))


if __name__ == "__main__":
    main()
