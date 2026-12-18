#!/usr/bin/env python3
"""Compose a wider H24 spacing with the rounded unprojected seed."""
from inspect import getsource
import json

import lau_density_grand33_tapered_window as base


def certificate():
    src = getsource(base.certificate)
    for old, new in (
        ("    L = 4300000000", "    L = 4233000000"),
        ("3650000000000", "3620000000000"),
        ("4099680000000", "4066418400000"),
        ("24000000", "32000000"),
        ("2**62", "2**63"),
        ('"193","203"', '"193","204"'),
        ("4426500000 and k < 2*(3034687946042-1)", "4248100000 and k < 2*(2855155118902-1)"),
    ):
        assert src.count(old) == 1, old
        src = src.replace(old, new)
    anchor = '    old = "    # Add the comparison"'
    assert src.count(anchor) == 1
    patch = ('    assert source.count("F(11225,10000)") == 1\n'
             '    source = source.replace("F(11225,10000)", "F(112332,100000)").replace("F(1232,10000)", "F(12332,100000)")\n')
    src = src.replace(anchor, "    g = g.replace('    # Add the comparison', " + repr(patch + "    # Add the comparison") + ", 1)\n" + anchor)
    edits = base.FINITE_EDITS
    old, mask = edits[0]
    assert mask == "z1_frac + kz_frac * r - Fraction(max(0,75-r),75)"
    scope = {**vars(base), "FINITE_EDITS": [(old, "z1_frac + kz_frac * r - Fraction(3*max(0,75-r),150)"), *edits[1:]]}
    exec(compile(src, "<H24 wider finite spacing>", "exec"), scope)
    return scope["certificate"]()


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
