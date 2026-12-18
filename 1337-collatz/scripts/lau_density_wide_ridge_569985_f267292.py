#!/usr/bin/env python3
"""Replay the faster finite-growth ridge of the depth-36 profile."""
from inspect import getsource
import json
import sys
import lau_density_grand33_extend510_shift_q36_t32late40_569993_1235051000 as ref

import lau_density_projection_frontier as frontier
def get_edit():
    def edit(src):
        anchor = "        unit = 2**80\n        d_plus_two,H=d+2,d+kstar\n"
        assert src.count(anchor) == 1
        src = src.replace(anchor, anchor + "        depths=(*depths,L+1)\n")
        anchor = "            for v in range(start,(H-1)//D+1):\n"
        assert src.count(anchor) == 1
        src = src.replace(anchor, """            if D==L+1:
                # Modulus <=1 on every projected cell: zero ternary saving.
                bars[D]=(start,[0]*((H-1)//D+1-start))
                continue
""" + anchor)
        anchor = "1+(L-60)*p//100 for p in (71,73,75,77,79,81)"
        assert src.count(anchor)==1
        src=src.replace(anchor,"1+(L-60)*p//200 for p in (136,142,146,150,154,156,157,158,159,160,161,162,163,164,166,168,170,174,178)")
        return frontier.edit(src)
    return edit

edit=get_edit()


def run(width, propagation_only=False, D0=569985000000):
    source=getsource(ref.certificate)
    for a,b in [
        ("569_993_000_000", f"{D0:_}"),
        ("640284536760",str(D0+D0*12332//100000)),
        ("F(27,100), F(1)", "F(27015,100000), F(1)"),
        ('"F(112333,100000)"','"F(112337,100000)"'),
        ("400000000000000,110", "610000000000000,112"),
        ("267293", "267292"),
    ]:
        assert source.count(a)==1,a
        source=source.replace(a,b)
    anchor="    scope=dict(vars(base)"
    assert source.count(anchor)==1
    source=source.replace(anchor,"    src = edit(src)\n"+anchor)
    source=source.replace("16385*(unit//512)","32767*(unit//1024)").replace("Fraction(16385,512)","Fraction(32767,1024)")
    scope=dict(vars(ref),edit=edit)
    exec(compile(source,"<569992 growth ridge>","exec"),scope)
    return scope["certificate"](width, propagation_only=propagation_only, initial=200)

if __name__=="__main__":
    argv=[int(s) for s in sys.argv[1:] if s!="--propagation"]
    print(json.dumps(run(argv[0],propagation_only="--propagation" in sys.argv,D0=argv[1] if len(argv)>1 else 569985000000),indent=2))
