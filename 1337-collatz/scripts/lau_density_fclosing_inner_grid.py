#!/usr/bin/env python3
"""Use a refined inner Fourier grid and a strict positive suffix gate."""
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
    old_grid, new_grid = '(L-60)*p//200 for p in (134,138,142,146,150,154,156,157,158,159,160,161,162,163,164,166,170,174,178)', '(L-60)*p//400 for p in (268,276,284,292,300,308,312,314,316,317,318,319,320,321,322,323,324,326,328,332,340,348,356)'
    assert src.count(old_grid)==1
    src=src.replace(old_grid, new_grid)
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
