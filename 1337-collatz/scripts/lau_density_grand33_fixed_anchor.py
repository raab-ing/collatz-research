#!/usr/bin/env python3
"""Compose the §89 one-anchor product with a fixed absolute selector reserve."""
from inspect import getsource
import json
import sys

import lau_density_grand33_anchor_full as base


def certificate(L):
    reserve = 249000
    mass = 146000000
    assert 3**58 > reserve*2**74 and (89*mass)**2 < 2**68
    src = getsource(base.certificate)
    for old, new in (
        ('    sq = getsource(knot.certificate)', '''    sq = getsource(knot.certificate).replace("F(1,240000)", "F(1,249000)").replace("240000*2**74","249000*2**74")'''),
        ('3620000000000','3615000000000'),
        ('4066418400000','4060801800000'),
        ('32000000',str(mass)),
        ('"2**63"','"2**68"'),
        ('"193","204"','"193","209"'),
        ('*knot.FINITE_EDITS[1:]]','*knot.FINITE_EDITS[1:], ("eps_A3_lo = (Iv.from_frac(reserve_A3_frac) * avail_raw_lo).lo_iv()", "eps_A3_lo = Iv.from_frac(Fraction(1,248999)).hi_iv()")]'),
    ):
        assert src.count(old)==1, old
        src=src.replace(old,new)
    scope=dict(vars(base))
    exec(compile(src,"<fixed-reserve wide spacing>","exec"),scope)
    ans = scope["certificate"](L)
    k=int(ans["seed"]["k"])
    assert L+2 <= 4228980000 and k < 2*(2833481334060-1)
    return ans


if __name__ == "__main__":
    print(json.dumps(certificate(int(sys.argv[1]) if len(sys.argv)>1 else 4227000000),indent=2))
