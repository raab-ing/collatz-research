#!/usr/bin/env python3
"""Directed cap-20 protected weight with a deeper residue-conditioned leaf."""
from array import array
import json

from lau_density_protected_residue_bootstrap import S, grouped, protected, stage


def replay():
    boot, mod, root = 9, 3**6, 3**15
    leaf = array("Q", [0, S, S])
    for _ in range(boot):
        leaf = stage(leaf, len(leaf)*3)
    bottom = grouped(leaf, mod)
    t = bottom
    depth = boot
    while len(t)*3 < root:
        t = stage(t, len(t)*3)
        depth += 1
    p, r = protected(t, root)
    old = 137805074220
    assert p > old
    return dict(scale=S, leaf_depth=boot, leaf_modulus=mod, leaf_minimum=min(x for x in bottom if x),
                edge_depth=depth+1, root_modulus=root, minimum=p, residue=r, previous=old, gain=p-old)


if __name__ == "__main__":
    print(json.dumps(replay(), indent=2))
