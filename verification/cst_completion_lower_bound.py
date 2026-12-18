"""Exact validation of the 110-block completion lower bound.

If a state (r,w) is coefficient-positive, then any suffix built from blocks
[1,1,z], with z arbitrary, remains coefficient-positive at every position.
The proof is finite power arithmetic: each full block multiplies the numerator
side by 3^2=9 and the length side by 2^3=8.
"""

import json
import random
from pathlib import Path

from cst_positive_fourier_weight_state import forward_weight_counts


def positive_state(length, weight):
    return 3 ** weight >= 2 ** length


def validate_free_choice_state(length, weight, depth, free_bits):
    """Validate one initial state and one choice of free block bits exactly."""
    assert len(free_bits) == depth // 3
    w = weight
    r = length
    steps = []
    ok = positive_state(r, w)
    blocks = []
    for z in free_bits:
        blocks.extend((1, 1, z))
    # Any incomplete final block is also safe, but the theorem count uses only
    # complete blocks. Validate the complete-block construction here.
    for pos, bit in enumerate(blocks, start=1):
        w += bit
        r += 1
        cur = positive_state(r, w)
        ok = ok and cur
        if pos in (1, 2, 3):
            steps.append({"position": pos, "weight": w, "positive": cur})
    return {
        "ok": ok,
        "final_length": r,
        "final_weight": w,
        "first_block": steps,
    }


def audit(max_length=14, depth=18, random_states=200):
    rows = []
    failures = []
    total = 0
    for r in range(1, max_length + 1):
        arr = forward_weight_counts(r)
        states = [(w, c) for w, c in enumerate(arr) if c]
        for w, prefix_count in states:
            # Exhaust all free bits for the first few states and sample later.
            nfree = min(depth // 3, 4)
            choices = list(range(2 ** nfree))
            for mask in choices:
                free = [(mask >> i) & 1 for i in range(nfree)]
                free.extend([0] * (depth // 3 - nfree))
                row = validate_free_choice_state(r, w, depth, free)
                total += 1
                if not row["ok"]:
                    failures.append({"length": r, "weight": w, "mask": mask, **row})
            if len(rows) < 12:
                row = validate_free_choice_state(r, w, depth, [0] * (depth // 3))
                rows.append({"length": r, "weight": w, "zero_free_bits": row})

    rng = random.Random(110)
    for _ in range(random_states):
        r = rng.randrange(20, 80)
        w = (r * 2 + 2) // 3  # generally positive, but reject if not
        if not positive_state(r, w):
            w = 1
            while not positive_state(r, w):
                w += 1
        free = [rng.randrange(2) for _ in range(depth // 3)]
        row = validate_free_choice_state(r, w, depth, free)
        total += 1
        if not row["ok"]:
            failures.append({"length": r, "weight": w, "random": True, **row})

    return {
        "theorem": "110-block free-choice completion lower bound",
        "max_length": max_length,
        "depth": depth,
        "validated_rows": total,
        "failures": failures,
        "sample_rows": rows,
        "lower_bound": "C_{r+3m}(r,w) >= 2^m for every coefficient-positive state",
    }


def main():
    result = audit()
    path = Path("data/cst-completion-lower-bound-110.json")
    path.write_text(json.dumps(result, indent=2))
    print(json.dumps({k: result[k] for k in ("validated_rows", "lower_bound")}, indent=2))
    print("failures", len(result["failures"]), "path", path)


if __name__ == "__main__":
    main()
