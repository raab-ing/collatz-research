"""Compare the repository's sieve with rStation 223 and 282. Run from the repo root."""

import json
from collections import Counter
from itertools import combinations
from pathlib import Path


def step(n):
    return (3 * n + 1) // 2 if n % 2 else n // 2


def band_exit(residue, modulus, depth):
    """Classify all n >= 2 in this class until first exit from [n, 9n/2]."""
    n = residue if residue >= 2 else residue + modulus
    lo, hi = n, n + modulus
    for _ in range(depth):
        if lo % 2 != hi % 2:
            raise ValueError("Prefix representatives differ in parity")
        lo, hi = step(lo), step(hi)
        # On this whole parity class both endpoint gaps are affine. Test the
        # sign at the first eligible n and the sign of its increment per lift.
        lower_increment = hi - lo - modulus
        upper_increment = 9 * modulus - 2 * (hi - lo)
        if lo < n:
            if lower_increment > 0:
                raise ValueError("Lower exit depends on class representative")
            return "down"
        if 2 * lo > 9 * n:
            if upper_increment > 0:
                raise ValueError("Upper exit depends on class representative")
            return "up"
        if lower_increment < 0 or upper_increment < 0:
            raise ValueError("Band survival depends on class representative")
    return "stays"


def sparse_starts(merger):
    # Fix the leading 1 at bit 71 and the low 12 bits. Choose all remaining
    # ones among positions 12 through 70, subject to total weight at most 8.
    allowed_mod9 = set(merger["remaining_start_residues_mod9"])
    for residue in merger["binary_residues_without_these_prefix_mergers"]:
        for extra in range(8 - residue.bit_count()):
            for bits in combinations(range(12, 71), extra):
                n = (1 << 71) + residue + sum(1 << j for j in bits)
                if n % 9 in allowed_mod9:
                    yield n


def first_descent(n):
    x = n
    for j in range(1, 553):
        x = step(x)
        if x < n:
            return j
    raise ValueError(f"No descent by the claimed 552-step bound for {n}")


def main():
    results = Path(__file__).resolve().parents[1] / "results"
    descent = json.loads((results / "descent-depth-12.json").read_text())
    merger = json.loads((results / "merger-depth-12.json").read_text())
    modulus = descent["modulus"]
    exits = [band_exit(r, modulus, descent["shortcut_steps"]) for r in range(modulus)]
    by_weight = {}
    for n in sparse_starts(merger):
        entry = by_weight.setdefault(n.bit_count(), {"count": 0, "max_steps": 0,
                                                     "least_maximizer": None})
        entry["count"] += 1
        steps = first_descent(n)
        if steps > entry["max_steps"] or (steps == entry["max_steps"] and n < entry["least_maximizer"]):
            entry.update(max_steps=steps, least_maximizer=n)
    report = {
        "start_minimum": 2,
        "shortcut_depth": descent["shortcut_steps"],
        "first_band_exit_all_binary_classes": Counter(exits),
        "first_band_exit_among_descent_survivors": Counter(exits[r] for r in descent["whole_surviving_classes"]),
        "sparse_merger_survivors": {
            "start_interval": [2**71, 2**72],
            "interval_convention": "lower included, upper excluded",
            "max_binary_weight": 8,
            "first_descent_by_weight": by_weight,
        },
    }
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
