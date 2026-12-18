#!/usr/bin/env python3
"""Compose the §87 projected seed with thirty-three signed degree-tail slabs and a fixed reserve."""
from inspect import getsource
import json
import sys

import lau_density_grand33_wide_many as base


def certificate(L):
    reserve = 1000000000
    mass = 1900000000
    assert 3**66 > reserve*2**74 and (89*mass)**2 < 2**75
    src = getsource(base.certificate)
    for old, new in (
        ('    sq = getsource(knot.certificate)', '''    sq = getsource(knot.certificate).replace("F(1,240000)", "F(1,1000000000)").replace("240000*2**74","1000000000*2**74").replace("3**58 >","3**66 >").replace("F(17,8), F(15)","F(67,32), F(15)")'''),
        ('3620000000000','3603000000000'),
        ('4066418400000','4047321960000'),
        ('32000000',str(mass)),
        ('"2**63"','"2**75"'),
        ('"193","204"','"193","216"'),
        ('*knot.FINITE_EDITS[1:]]','*knot.FINITE_EDITS[1:], ("eps_A3_lo = (Iv.from_frac(reserve_A3_frac) * avail_raw_lo).lo_iv()", "eps_A3_lo = Iv.from_frac(Fraction(1,999999999)).hi_iv()")]'),
    ):
        assert src.count(old)==1, old
        src=src.replace(old,new)
    assert src.count("unit//512") == 3 and src.count("Fraction(1,512)") == 1
    src=src.replace("unit//512","4097*(unit//512)").replace("Fraction(1,512)","Fraction(4097,512)")
    scope=dict(vars(base))
    exec(compile(src,"<fixed-reserve wide spacing>","exec"),scope)
    original = base.knot.atom_tail
    atom = getsource(original)
    for o,n in (("step=d//x","step=d//(4*x)"),("range(7)","range(33)"),("if i==6:","if i==32:")):
        assert atom.count(o)==1, o
        atom=atom.replace(o,n)
    tail_scope=dict(vars(base.knot))
    exec(compile(atom,"<nineteen signed slabs>","exec"),tail_scope)
    base.knot.atom_tail=tail_scope["atom_tail"]
    try:
        ans = scope["certificate"](L)
    finally:
        base.knot.atom_tail=original
    k=int(ans["seed"]["k"])
    assert L+2 <= 4228980000 and k < 2*(2833481334060-1)
    return ans


if __name__ == "__main__":
    print(json.dumps(certificate(int(sys.argv[1]) if len(sys.argv)>1 else 4217800000),indent=2))
