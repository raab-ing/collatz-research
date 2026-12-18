#!/usr/bin/env python3
"""Replay one nearby selector period on the corrected short-window grid."""
from inspect import getsource
import json
import sys
import lau_density_fclosing_fine_empty_interval as fine


def run(width, D0, period, library=None):
    original = fine.getsource

    def period_source(fn):
        s = original(fn)
        if fn is fine.extended:
            marker = "200929500000,225708125940"
            assert s.count(marker) == 1
            s = s.replace(marker, f"{D0},{period}")
        return s

    fine.getsource = period_source
    try:
        return fine.run(width, library)
    finally:
        fine.getsource = original


if __name__ == "__main__":
    print(json.dumps(run(*map(int, sys.argv[1:4]), *sys.argv[4:]), indent=2))
