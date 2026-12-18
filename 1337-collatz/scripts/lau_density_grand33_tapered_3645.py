#!/usr/bin/env python3
"""Compose the smaller H24 period with the rounded unprojected seed."""
from inspect import getsource
import json

import lau_density_grand33_tapered_window as base


def certificate():
    src = getsource(base.certificate)
    for old, new in (
        ("    L = 4300000000", "    L = 4280000000"),
        ("3650000000000", "3645000000000"),
        ("4099680000000", "4094064000000"),
        ("24000000", "112000000"),
        ("2**62", "2**67"),
        ('"193","203"', '"193","208"'),
        ("4426500000 and k < 2*(3034687946042-1)", "4300000000 and k < 2*(2006751019911-1)"),
    ):
        assert src.count(old) == 1, old
        src = src.replace(old, new)
    edits = base.FINITE_EDITS
    old, mask = edits[0]
    assert mask == "z1_frac + kz_frac * r - Fraction(max(0,75-r),75)"
    scope = {**vars(base), "FINITE_EDITS": [(old, "z1_frac + kz_frac * r - Fraction(3*max(0,75-r),150)"), *edits[1:]]}
    exec(compile(src, "<H24 taper at 3.645T>", "exec"), scope)
    return scope["certificate"]()


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
