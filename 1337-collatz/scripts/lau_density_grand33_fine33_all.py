#!/usr/bin/env python3
"""Compose the §89 one-anchor seed with thirty-three signed degree-tail slabs and a fixed reserve."""
from inspect import getsource
import json
import sys

import lau_density_grand33_anchor_full as base


def certificate(L,shorten_all=False,widen_splits=False):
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
    for old,new in (('gate+" - credit"','gate.replace(" + 71"," + 79")+" - credit"'),("+71","+79"),("-71+credit","-79+credit"),("kstar-142","kstar-158")):
        assert src.count(old)==1, old
        src=src.replace(old,new)
    if shorten_all:
        for old,new in (
            ("k+L-max(prefix_depths)+1","k+L-64-max(prefix_depths)+1"),
            ("last_trim=kstar-2","last_trim=kstar-1"),
            ("and last_trim<kstar-1","and last_trim==kstar-1"),
            ("hh=kstar+L-J","hh=kstar+Lshort-J"),
            ("trim=kstar-2","trim=kstar-1"),
            ("keep=1","keep=0"),
        ):
            assert src.count(old)==1,old
            src=src.replace(old,new)
    if widen_splits:
        old="(49,51,53,55,57)"
        assert src.count(old)==1
        src=src.replace(old,"(47,49,51,53,55,57,59,61,63,65)")
    scope=dict(vars(base))
    exec(compile(src,"<fixed-reserve wide spacing>","exec"),scope)
    original = base.knot.atom_tail
    atom = getsource(original)
    for o,n in (("step=d//x","step=d//(4*x)"),("range(7)","range(33)"),("if i==6:","if i==32:")):
        assert atom.count(o)==1, o
        atom=atom.replace(o,n)
    tail_scope=dict(vars(base.knot))
    exec(compile(atom,"<thirty-three signed slabs>","exec"),tail_scope)
    base.knot.atom_tail=tail_scope["atom_tail"]
    try:
        ans = scope["certificate"](L)
    finally:
        base.knot.atom_tail=original
    k=int(ans["seed"]["k"])
    assert L+2 <= 4228980000 and k < 2*(2833481334060-1)
    if shorten_all:
        ans['seed']['name'] = 'No long anchor; conductor-wise maxima on every shorter window'
    return ans


if __name__ == "__main__":
    print(json.dumps(certificate(int(sys.argv[1]) if len(sys.argv)>1 else 4217800000, 'all' in sys.argv, 'wide' in sys.argv),indent=2))
