"""Replay the Hercher and Barina sieve comparisons in docs/prior-art/mergers-and-sieves.md."""

import argparse
import hashlib
import json
from pathlib import Path

from descent import certificate


def hercher_classes():
    depth = 12
    survivors = certificate(depth)["whole_surviving_classes"]
    guaranteed = []
    one_halving = 0
    need_more_bits = []
    for residue in survivors:
        successor = residue + 1
        power_of_two = successor & -successor
        odd_steps = power_of_two.bit_length() - 1
        if odd_steps + 2 > depth:
            need_more_bits.append(residue)
        elif (pow(3, odd_steps, 4) * (successor // power_of_two)) % 4 == 1:
            guaranteed.append(residue)
        else:
            one_halving += 1
    return {
        "shortcut_steps": depth,
        "whole_survivors": len(survivors),
        "guaranteed_smaller_start_merge": guaranteed,
        "exactly_one_halving_count": one_halving,
        "need_more_bits": need_more_bits,
    }


def barina_bitmap():
    depth = 16
    data = certificate(depth)
    if data["partial_surviving_classes"]:
        raise ValueError("The comparison requires whole-class survival at depth 16")
    survivors = set(data["whole_surviving_classes"])
    seen = set()
    bitmap = bytearray(data["modulus"] // 8)
    for residue in range(data["modulus"]):
        value = residue
        odd_inputs = 0
        for _ in range(depth):
            if value % 2:
                value = (3 * value + 1) // 2
                odd_inputs += 1
            else:
                value //= 2
        signature = odd_inputs, value
        if residue in survivors and signature not in seen:
            bitmap[residue // 8] |= 1 << (residue % 8)
        seen.add(signature)
    retained = sum(byte.bit_count() for byte in bitmap)
    return bitmap, {
        "shortcut_steps": depth,
        "whole_survivors": len(survivors),
        "merge_with_smaller_residue": len(survivors) - retained,
        "retained": retained,
        "bitmap_sha256": hashlib.sha256(bitmap).hexdigest(),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--compare-map", type=Path, help="check the published esieve-16.map byte for byte")
    args = parser.parse_args()
    bitmap, barina = barina_bitmap()
    if args.compare_map and bitmap != args.compare_map.read_bytes():
        parser.exit(1, "Published bitmap differs from the reconstructed bitmap\n")
    print(json.dumps({"hercher": hercher_classes(), "barina": barina}, indent=2))
