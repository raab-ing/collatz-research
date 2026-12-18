#!/usr/bin/env python3
"""Replay the first directed propagation guard failure on the lower period."""
from inspect import getsource
import json
import sys
from lau_density_fclosing_adaptive_halfsteps_550 import run

def replay(library=None):
    old = "200929550000,225708182106"
    s = getsource(run)
    assert s.count(old) == 1
    D0, d, width = 200929500000, 225708125940, 617121175
    ns = dict(run.__globals__)
    exec(compile(s.replace(old, f"{D0},{d}"), "<lower period diagnostic>", "exec"), ns)
    prefix = "H24 Tier 1C with segmented terminal clocks: "
    expected = "c_cur dropped below 1/100000000 at r=112"
    try:
        ns["run"](width, library)
    except AssertionError as e:
        if str(e) != prefix + expected:
            raise
    else:
        raise AssertionError("expected lower-period diagnostic did not occur")
    return dict(D0=D0, period=d, nominal_width=width, branch="propagation",
                iteration=112, required_guard="c_cur > 1/100000000",
                result="guard failed; no Fourier or census certificate")

if __name__ == "__main__":
    if len(sys.argv) > 2:
        raise SystemExit("usage: SCRIPT [ABSOLUTE_GMP_LIBRARY_PATH]")
    print(json.dumps(replay(*sys.argv[1:]), indent=2))
