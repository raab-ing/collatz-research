#!/usr/bin/env python3
"""Replay the protected cap-24 uniform coefficient at directed 54-bit scale."""
from array import array
from math import floor
from fractions import Fraction
import json
import lau_density_protected_residue_bootstrap as boot

def replay():
    boot.S, boot.CAP = 2**54, 24
    scale = boot.S
    leaf = array("Q", [0, scale, scale])
    leaf_depth = 13
    for _ in range(leaf_depth):
        leaf = boot.stage(leaf, len(leaf)*3)
    bottom = boot.grouped(leaf, 3**6)
    scores = bottom
    for _ in range(8):
        scores = boot.stage(scores, len(scores)*3)
    minimum, residue = boot.protected(scores, 3**15)
    old = Fraction(137805101109,2**37)
    epsilon = Fraction(18493539508692408115497587762163353296545589072253087586588603788741796864,4**144)
    gap = Fraction(minimum,scale)-old-epsilon
    assert gap > 0
    return dict(scale=scale, cap=24, leaf_modulus=3**6, leaf_depth=leaf_depth,
                edge_depth=leaf_depth+9, root_modulus=3**15, minimum=minimum,
                residue=residue, gain_floor_trillionths=floor(gap*10**12))

if __name__ == "__main__":
    print(json.dumps(replay(),indent=2))
