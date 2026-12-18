"""Exact Parseval/orthogonality audit for critical inverse-residue spectra."""

import cmath
import json
import time
from pathlib import Path

from cst_inverse_rotation_law import inverse_residue


def critical_words_bruteforce(length, crossing_weight):
    words = []

    def rec(bits, weight):
        pos = len(bits)
        if pos == length:
            if weight == crossing_weight + 1 and bits[-1] == 1:
                words.append(bits)
            return
        for bit in (0, 1):
            nw = weight + bit
            if 3 ** nw >= 2 ** (pos + 1):
                rec(bits + [bit], nw)

    rec([], 0)
    return words


def exact_spectrum(length, residues):
    mod = 1 << length
    return [
        sum(cmath.exp(2j * cmath.pi * a * x / mod) for x in residues)
        for a in range(mod)
    ]


def validate_small():
    rows = []
    for length, d in [(2, 1), (5, 3), (8, 5)]:
        words = critical_words_bruteforce(length, d)
        residues = [inverse_residue(bits) for bits in words]
        F = len(residues)
        mod = 1 << length
        spectrum = exact_spectrum(length, residues)
        odd_energy = sum(abs(spectrum[a]) ** 2 for a in range(mod) if a & 1)
        even_energy = sum(abs(spectrum[a]) ** 2 for a in range(mod) if not (a & 1))
        antipodal = sum(
            1 for x in residues if ((x + (mod // 2)) % mod) in set(residues)
        )
        rows.append({
            "length": length,
            "crossing_weight": d,
            "critical_population": F,
            "odd_frequency_count": mod // 2,
            "odd_energy": round(odd_energy),
            "odd_energy_float_error": abs(odd_energy-round(odd_energy)),
            "predicted_odd_energy": (mod // 2) * F,
            "even_energy": round(even_energy),
            "even_energy_float_error": abs(even_energy-round(even_energy)),
            "predicted_even_energy": (mod // 2) * F,
            "antipodal_pairs": antipodal,
            "odd_energy_exact": abs(odd_energy - (mod // 2) * F) < 1e-6,
            "even_energy_exact": abs(even_energy - (mod // 2) * F) < 1e-6,
        })
    return rows


def conditional_critical_residues_bruteforce(length, prefix):
    """Brute-force inverse residues of unpaired terminal-one completions."""
    prefix = tuple(prefix)
    r = len(prefix)
    residues = []

    def rec(bits, weight):
        pos = len(bits)
        if pos == length:
            if bits[-1] != 1:
                return
            zero = bits[:-1] + [0]
            zero_weight = sum(zero)
            # The terminal-one word is unpaired exactly when its zero sibling
            # fails coefficient positivity at the final length.
            if 3 ** zero_weight < 2 ** length:
                residues.append(inverse_residue(bits))
            return
        for bit in (0, 1):
            if pos < r and bit != prefix[pos]:
                continue
            nw = weight + bit
            if 3 ** nw >= 2 ** (pos + 1):
                rec(bits + [bit], nw)

    rec([], 0)
    return residues


def validate_conditional_small():
    rows = []
    test_cases = []
    for length in range(4, 10):
        for prefix in [(1,), (1, 1), (1, 1, 0), (1, 1, 1)]:
            if len(prefix) < length:
                test_cases.append((length, prefix))
    for length, prefix in test_cases:
        residues = conditional_critical_residues_bruteforce(length, prefix)
        if not residues:
            continue
        F = len(residues)
        mod = 1 << length
        spectrum = exact_spectrum(length, residues)
        odd_energy = sum(abs(spectrum[a]) ** 2 for a in range(mod) if a & 1)
        antipodal = sum(
            1 for x in residues if ((x + (mod // 2)) % mod) in set(residues)
        )
        rows.append({
            "length": length,
            "prefix": "".join(map(str, prefix)),
            "critical_population": F,
            "odd_energy": odd_energy,
            "predicted_odd_energy": (mod // 2) * F,
            "antipodal_pairs": antipodal,
            "exact": abs(odd_energy - (mod // 2) * F) < 1e-6 and antipodal == 0,
        })
    return rows


def main():
    start = time.time()
    rows = validate_small()
    conditional_rows = validate_conditional_small()
    failures = [
        row for row in rows
        if not row["odd_energy_exact"] or not row["even_energy_exact"] or row["antipodal_pairs"]
    ]
    conditional_failures = [row for row in conditional_rows if not row["exact"]]
    out = {
        "schema": "cst-critical-parseval/v2",
        "theorem": "for every conditional fixed-terminal critical inverse-residue population, the mean squared odd-frequency Fourier magnitude is exactly the critical population",
        "rows": rows,
        "conditional_rows": conditional_rows,
        "failures": failures,
        "conditional_failures": conditional_failures,
        "seconds": time.time() - start,
    }
    path = Path("data/cst-critical-parseval.json")
    path.write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps({"rows": len(rows), "conditional_rows": len(conditional_rows), "failures": len(failures), "conditional_failures": len(conditional_failures), "path": str(path)}, indent=2))


if __name__ == "__main__":
    main()
