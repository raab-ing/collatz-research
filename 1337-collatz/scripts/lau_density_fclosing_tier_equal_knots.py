#!/usr/bin/env python3
"""Exact equal-log finite partitions for the tiered closing-letter proof."""
import argparse
from fractions import Fraction as F
from inspect import getsource
import json
import linecache
import lau_density_f30342_signed_nested as signed
import lau_density_fclosing_tier_signed_nested as tier

def root(a,p,b):
    lo,hi=0,b+1
    while hi-lo>1:
        m=(lo+hi)//2
        if m**p<=a:
            lo=m
        else:
            hi=m
    assert lo**p<=a<(lo+1)**p
    return lo

def run(width,period,blocks=13,propagation_only=False):
    assert 10<=blocks<=15
    old=signed.knot_choice
    src=getsource(old)
    a="    knots=[m]"
    assert src.count(a)==1
    src=src.replace(a,"    ratios=tuple(F(root(m**(blocks-i)*Q**i,blocks,Q),m) for i in range(1,blocks))\n"+a)
    label="<exact finite equal-log knots>"
    linecache.cache[label]=(len(src),None,src.splitlines(keepends=True),label)
    scope=dict(vars(signed),root=root,blocks=blocks)
    exec(compile(src,label,"exec"),scope)
    signed.knot_choice=scope["knot_choice"]
    try:
        return tier.run(width,period,propagation_only)
    finally:
        signed.knot_choice=old
        del linecache.cache[label]

if __name__=="__main__":
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("width",type=int)
    cli.add_argument("period",type=int)
    cli.add_argument("--blocks",type=int,default=13)
    cli.add_argument("--propagation",action="store_true")
    a=cli.parse_args()
    print(json.dumps(run(a.width,a.period,a.blocks,a.propagation),indent=2))
