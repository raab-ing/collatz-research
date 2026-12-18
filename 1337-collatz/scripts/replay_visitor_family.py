"""Replay the early merger in rStation paper 178/v1 against our residual classes."""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def shortcut(n):
    return (3 * n + 1) // 2 if n % 2 else n // 2


def affine_endpoint(start, stride, steps):
    """Track the value on start + i*stride and prove parities are fixed."""
    for _ in range(steps):
        if stride % 2:
            raise ValueError("The specified progression does not fix the next input parity")
        if start % 2:
            stride *= 3
        start, stride = shortcut(start), stride // 2
    return start, stride


def replay():
    start, stride = 158079, 8 * 3**24
    visitor, visitor_stride = 153851, 2**41
    target = affine_endpoint(start, stride, 3)
    if target != affine_endpoint(visitor, visitor_stride, 41):
        raise ValueError("The two affine endpoints differ")
    if visitor >= start or visitor_stride > stride:
        raise ValueError("The visitor must be smaller for every nonnegative index")

    # Enumerate the COMPLETE orbits of smaller starts, up to their first 1.
    # The targets are all outside the 1,2 cycle. Fail if any path exceeds the cap.
    original = [start]
    for _ in range(3):
        original.append(shortcut(original[-1]))
    arrivals = {x: [] for x in original}
    for source in range(1, start):
        x = source
        for time in range(1001):
            if x == 1:
                break
            if x in arrivals:
                arrivals[x].append([source, time])
            x = shortcut(x)
        else:
            raise ValueError(f"Start {source} did not hit 1 by time 1000")

    data = json.loads((ROOT / "results/merger-depth-12.json").read_text())
    survivors = set(data["binary_residues_without_these_prefix_mergers"])
    modulus = data["combined_modulus"]
    # Adding 512 strides preserves the residue modulo 4096 and the full mod-9 class.
    representatives = [start + stride * i for i in range(512)]
    eligible = [n for n in representatives if n % 4096 in survivors
                and n % 9 in data["remaining_start_residues_mod9"]]
    return {
        "source": "https://rstation.ai/problems/collatz/papers/178/v1",
        "replay": "python3 scripts/replay_visitor_family.py",
        "start_and_stride": [start, stride],
        "visitor_and_stride": [visitor, visitor_stride],
        "meeting_value_and_stride": list(target),
        "arrivals_from_smaller_starts_at_first_four_states": [
            {"original_clock": j, "value": x, "source_clock_pairs": arrivals[x]}
            for j, x in enumerate(original)
        ],
        "residual_modulus": modulus,
        "residual_classes_intersected": len({n % modulus for n in eligible}),
        "modulus_of_certified_subclasses": 512 * stride,
        "first_intersection": {"index": (eligible[0] - start) // stride, "start": eligible[0]},
    }


if __name__ == "__main__":
    print(json.dumps(replay(), indent=2))
