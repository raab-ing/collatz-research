"""Certify the first of a marked visit, a hit on 1, or descent, in shortcut time."""

import json
from pathlib import Path

MARKED = ((7, 8), (4089, 4096))
WITNESS = 431_905_787


def step(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def word(start, length):
    bits = []
    for _ in range(length):
        bits.append(str(start % 2))
        start = step(start)
    return "".join(bits)


def trajectory(start, steps):
    values = [start]
    for _ in range(steps):
        values.append(step(values[-1]))
    return values


def certify():
    markers = tuple(word(r, m.bit_length() - 1) for r, m in MARKED)
    # At depth k, m is the smallest n >= 2 in the class modulo 2**k.
    # Two direct trajectories, one period apart, give the exact affine slope.
    live = [2]
    widths = []
    selected = {}
    for depth in range(1, 30):
        modulus = 1 << depth
        children = [m + extra for m in live for extra in (0, modulus // 2)]
        live = []
        for m in children:
            if word(m, depth).endswith(markers):
                continue
            end = trajectory(m, depth)[-1]
            increment = trajectory(m + modulus, depth)[-1] - end
            if end >= m or increment > modulus:
                live.append(m)
        widths.append(len(live))
        if depth in (12, 28):
            selected[depth] = sorted(live)
    data = Path(__file__).resolve().parents[1] / "results/descent-depth-12.json"
    survivors = json.loads(data.read_text())["whole_surviving_classes"]
    first_event = next((t, x) for t, x in enumerate(trajectory(WITNESS, 29))
                       if x == 1 or x < WITNESS or any(x % m == r for r, m in MARKED))
    return {
        "marks": MARKED,
        "parity_words": markers,
        "surviving_class_counts_depths_1_to_29": widths,
        "surviving_minima_at_selected_depths": selected,
        "original_depth_12_survivors_containing_111": sum("111" in word(n, 12) for n in survivors),
        "sharpness_witness": WITNESS,
        "witness_first_event_time_and_value": first_event,
    }


if __name__ == "__main__":
    print(json.dumps(certify(), indent=2))
