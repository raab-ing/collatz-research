"""Compute the exact starts n >= 2 with no strict descent through a given depth."""

import argparse
import json


def survival_bound(residue: int, depth: int) -> int | None:
    """Tightest upper bound imposed by the prefixes, or None when the whole class survives.

    Each prefix with slope below one imposes an upper bound on a surviving
    start. Intersect those bounds before restricting to the residue class.
    """
    multiplier, offset, denominator = 1, 0, 1
    bound = None
    for _ in range(depth):
        value = (multiplier * residue + offset) // denominator
        if value % 2:
            multiplier *= 3
            offset = 3 * offset + denominator
        denominator *= 2
        if multiplier < denominator:
            cutoff = offset // (denominator - multiplier)
            bound = cutoff if bound is None else min(bound, cutoff)
    return bound


def certificate(depth: int) -> dict:
    if depth < 1:
        raise ValueError("depth must be positive")
    modulus = 2**depth
    entire_classes = []
    partial_classes = []
    for residue in range(modulus):
        bound = survival_bound(residue, depth)
        if bound is None:
            entire_classes.append(residue)
            continue
        first = residue if residue >= 2 else residue + modulus
        if first <= bound:
            last = bound - (bound - residue) % modulus
            partial_classes.append({"residue": residue, "last_start": last})
    return {
        "shortcut_steps": depth,
        "modulus": modulus,
        "minimum_start": 2,
        "whole_surviving_classes": entire_classes,
        "partial_surviving_classes": partial_classes,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--depth", type=int, required=True, help="number of shortcut steps")
    args = parser.parse_args()
    if args.depth < 1:
        parser.error("--depth must be positive")
    print(json.dumps(certificate(args.depth), indent=2))
