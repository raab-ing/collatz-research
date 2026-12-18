#!/usr/bin/env python3
"""Scan the fine projection grid with an empty middle interval allowed."""
from inspect import getsource
import json
import sys

import lau_density_fclosing_adaptive_extended_grid as extended
import lau_density_grand33_scan_shift_q36_t31_569993_tail_charge as shared


def run(width, gmp_library=None):
    source = getsource(extended)
    old = "(L-60)*p//12800 for p in ("
    if source.count(old) != 1:
        raise ArithmeticError("extended projection grid not found")
    start = source.index(old) + len(old)
    end = source.index(")", start)
    numerators = sorted(
        {2 * int(p) for p in source[start:end].split(",")}
        | set(range(20557, 20580, 2))
        | set(range(24448, 25345, 128))
    )
    source = source[:start] + ",".join(map(str, numerators)) + source[end:]
    source = source.replace(old, "(L-60)*p//25600 for p in (")
    scope = {"__name__": "fine_projection_adapter"}
    exec(compile(source, "<fine projection adapter>", "exec"), scope)
    original = shared.getsource

    def geometry_source(fn):
        body = original(fn)
        if fn is not shared.base.certificate:
            return body
        before = "        assert 1 <= j0 <= j1 < v\n        cnt = j1-j0+1"
        after = ("        j1 = min(v, j1)\n"
                 "        assert 1 <= j0 and 0 <= j1 <= v\n"
                 "        cnt = max(0, j1-j0+1)")
        if body.count(before) != 1:
            raise ArithmeticError("projection geometry not found")
        return body.replace(before, after)

    shared.getsource = geometry_source
    try:
        return scope["run"](width, gmp_library)
    finally:
        shared.getsource = original


if __name__ == "__main__":
    print(json.dumps(run(int(sys.argv[1]), *sys.argv[2:]), indent=2))
