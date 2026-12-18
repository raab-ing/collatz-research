#!/usr/bin/env python3
"""Add four upper interior Fourier depths and require a strict suffix gate."""
from inspect import getsource
import json
import linecache
import sys

import lau_density_fclosing_centered_fixed_suffix as legacy


def run(width):
    src = getsource(legacy)
    for old,new in (
        ("-unit//1024-S0", "-S0"),
        ("+G_corrected*unit>-unit//1024", "+G_corrected*unit>0"),
    ):
        assert src.count(old)==1
        src=src.replace(old,new)
    old_grid, new_grid = '(L-60)*p//200 for p in (134,138,142,146,150,154,156,157,158,159,160,161,162,163,164,166,170,174,178)', '(L-60)*p//1600 for p in (1072,1104,1136,1168,1200,1232,1248,1256,1264,1268,1272,1276,1278,1280,1282,1283,1284,1285,1286,1287,1288,1289,1290,1292,1296,1304,1312,1328,1360,1392,1424)'
    assert src.count(old_grid)==1
    src=src.replace(old_grid, new_grid)
    old = "replay_at(width,200950000000,225731154000,2**34)"
    assert src.count(old)==1
    src=src.replace(old, "replay_at(width,200944300000,225724751076,2**34)")
    assert src.count('    ratios=tuple(F(root(m**(13-i)*Q**i,13,Q),m) for i in range(1,13))') == 1
    src = src.replace('    ratios=tuple(F(root(m**(13-i)*Q**i,13,Q),m) for i in range(1,13))', '    from decimal import Decimal, localcontext\n    def directed_thinned_root(t):\n        a,b=t.numerator,t.denominator\n        with localcontext() as dc:\n            dc.prec=100\n            z=int(((Decimal(b-a)*Decimal(m).ln()+Decimal(a)*Decimal(Q).ln())/Decimal(b)).exp())\n        rad=m**(b-a)*Q**a\n        while z**b>rad:\n            z-=1\n        while (z+1)**b<=rad:\n            z+=1\n        assert z**b<=rad<(z+1)**b\n        return z\n    u=[F(i,13) for i in range(1,13)]\n    ratios=tuple(F(directed_thinned_root(x+F(-1,64)*x*(1-x)),m) for x in u)')
    name = "<positive centered suffix>"
    linecache.cache[name]=(len(src),None,src.splitlines(keepends=True),name)
    scope={"__name__":"positive_centered_suffix"}
    try:
        exec(compile(src,name,"exec"),scope)
        return scope["run"](width)
    finally:
        del linecache.cache[name]


if __name__=="__main__":
    print(json.dumps(run(int(sys.argv[1])),indent=2))
