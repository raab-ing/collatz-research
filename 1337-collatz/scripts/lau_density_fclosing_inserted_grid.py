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
    old_grid, new_grid = '(L-60)*p//200 for p in (134,138,142,146,150,154,156,157,158,159,160,161,162,163,164,166,170,174,178)', '(L-60)*p//800 for p in (536,552,568,584,600,616,624,628,632,634,636,638,639,640,641,642,643,644,645,646,648,652,656,664,680,696,712)'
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
