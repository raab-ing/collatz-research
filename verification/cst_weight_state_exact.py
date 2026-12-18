"""Exact cyclotomic validation of the conditional weight-state Fourier theorem."""

import json
import time
from collections import defaultdict


def positive_word(bits):
    w = 0
    for pos, bit in enumerate(bits, 1):
        w += bit
        if 3 ** w < 2 ** pos:
            return False
    return True


def inverse_residue_mod(bits, modulus):
    inv3 = 1
    # Compute powers of 3^-1 iteratively modulo the given power of two.
    base = pow(3, -1, modulus)
    powers = [1]
    for _ in range(len(bits) + 1):
        powers.append((powers[-1] * base) % modulus)
    x = 0
    w = 0
    pieces = []
    for pos, bit in enumerate(bits):
        if bit:
            w += 1
            term = (-(1 << pos) * powers[w]) % modulus
            x = (x + term) % modulus
            pieces.append((pos, w, term))
    return x, pieces


def canonical_cyclotomic_add(acc, exponent, coeff, modulus):
    """Add coeff*zeta^exponent in Z[zeta]/(zeta^(m/2)+1)."""
    exponent %= modulus
    half = modulus // 2
    if exponent >= half:
        exponent -= half
        coeff = -coeff
    if coeff:
        acc[exponent] = acc.get(exponent, 0) + coeff
        if acc[exponent] == 0:
            del acc[exponent]


def exact_completion_coefficient(length, prefix, frequency):
    """Exact sparse cyclotomic coefficient for one conditional Fourier sum."""
    modulus = 1 << length
    acc = {}
    prefix = tuple(prefix)

    def rec(pos, weight, residue):
        if pos == length:
            exponent = (frequency * residue) % modulus
            canonical_cyclotomic_add(acc, exponent, 1, modulus)
            return
        for bit in (0, 1):
            if pos < len(prefix) and bit != prefix[pos]:
                continue
            nw = weight + bit
            if 3 ** nw < 2 ** (pos + 1):
                continue
            nr = residue
            if bit:
                nr = (nr - (1 << pos) * pow(3, -nw, modulus)) % modulus
            rec(pos + 1, nw, nr)

    rec(0, 0, 0)
    return acc


def shift_cyclotomic(poly, shift, modulus):
    out = {}
    for exponent, coeff in poly.items():
        canonical_cyclotomic_add(out, exponent + shift, coeff, modulus)
    return out


def validate_exact(lengths=range(4, 11), frequencies=(0, 1, 2, 3, 5, 7)):
    rows = []
    failures = []
    comparisons = 0
    for L in lengths:
        modulus = 1 << L
        for r in range(2, L):
            groups = defaultdict(list)
            for mask in range(1 << r):
                bits = tuple((mask >> (r - 1 - i)) & 1 for i in range(r))
                if positive_word(bits):
                    groups[sum(bits)].append(bits)
            for weight, prefixes in sorted(groups.items()):
                if len(prefixes) < 2:
                    continue
                base = prefixes[0]
                base_shift, _ = inverse_residue_mod(base, modulus)
                for other in prefixes[1:]:
                    other_shift, _ = inverse_residue_mod(other, modulus)
                    for a in frequencies:
                        sb = exact_completion_coefficient(L, base, a)
                        so = exact_completion_coefficient(L, other, a)
                        # Remove the constant prefix phases.  Equality of these
                        # canonical sparse cyclotomic vectors is the strong form.
                        cb = shift_cyclotomic(sb, -a * base_shift, modulus)
                        co = shift_cyclotomic(so, -a * other_shift, modulus)
                        comparisons += 1
                        ok = cb == co
                        rows.append({
                            "length": L,
                            "prefix_length": r,
                            "weight": weight,
                            "base_prefix": "".join(map(str, base)),
                            "other_prefix": "".join(map(str, other)),
                            "frequency": a,
                            "equal_after_phase_removal": ok,
                            "canonical_terms_base": len(cb),
                            "canonical_terms_other": len(co),
                        })
                        if not ok:
                            failures.append(rows[-1])
    return {
        "schema": "cst-weight-state-exact-cyclotomic/v1",
        "lengths": list(lengths),
        "frequencies": list(frequencies),
        "comparisons": comparisons,
        "failures": failures,
        "rows": rows,
    }


def validate_exact_grouped(lengths=range(4, 11), exhaustive_through=8, sample_frequencies=(0, 1, 2, 3, 5, 7)):
    pair_rows = []
    failures = []
    comparisons = 0
    for L in lengths:
        modulus = 1 << L
        frequencies = tuple(range(modulus)) if L <= exhaustive_through else sample_frequencies
        for r in range(2, L):
            groups = defaultdict(list)
            for mask in range(1 << r):
                bits = tuple((mask >> (r - 1 - i)) & 1 for i in range(r))
                if positive_word(bits):
                    groups[sum(bits)].append(bits)
            for weight, prefixes in sorted(groups.items()):
                if len(prefixes) < 2:
                    continue
                base = prefixes[0]
                base_shift, _ = inverse_residue_mod(base, modulus)
                for other in prefixes[1:]:
                    other_shift, _ = inverse_residue_mod(other, modulus)
                    frequency_failures = []
                    count_matches = True
                    for a in frequencies:
                        sb = exact_completion_coefficient(L, base, a)
                        so = exact_completion_coefficient(L, other, a)
                        cb = shift_cyclotomic(sb, -a * base_shift, modulus)
                        co = shift_cyclotomic(so, -a * other_shift, modulus)
                        comparisons += 1
                        if cb != co:
                            frequency_failures.append(a)
                        if a == 0:
                            count_matches = len(cb) == len(co) == 1 and cb.get(0) == co.get(0) and 0 in cb
                    row = {
                        "length": L,
                        "prefix_length": r,
                        "weight": weight,
                        "base_prefix": "".join(map(str, base)),
                        "other_prefix": "".join(map(str, other)),
                        "frequencies_checked": len(frequencies),
                        "all_frequencies_modulus": L <= exhaustive_through,
                        "frequency_failures": frequency_failures,
                        "frequency_zero_count_match": count_matches,
                    }
                    pair_rows.append(row)
                    if frequency_failures or not count_matches:
                        failures.append(row)
    return {
        "schema": "cst-weight-state-exact-cyclotomic/v2",
        "lengths": list(lengths),
        "exhaustive_frequency_through_length": exhaustive_through,
        "sample_frequencies_longer_lengths": list(sample_frequencies),
        "comparisons": comparisons,
        "pair_rows": pair_rows,
        "failures": failures,
    }


def main():
    start = time.time()
    out = validate_exact_grouped()
    out["seconds"] = time.time() - start
    path = "data/cst-weight-state-exact-cyclotomic-v2.json"
    open(path, "w").write(json.dumps(out, indent=2) + "\n")
    print(json.dumps({
        "comparisons": out["comparisons"],
        "prefix_pair_rows": len(out["pair_rows"]),
        "failures": len(out["failures"]),
        "seconds": out["seconds"],
    }, indent=2), path)

if __name__ == "__main__":
    main()
