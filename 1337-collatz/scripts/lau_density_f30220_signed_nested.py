#!/usr/bin/env python3
"""Replay the centered nested-offset density proof with the lattice Fourier bound."""
import argparse
import json
from inspect import getsource
import lau_density_f30342_floor34 as base
import lau_density_f30342_signed_nested as signed

def run(width,period,propagation_only=False):
    original=base.run
    src=getsource(original)
    assert src.count("30342")==1
    ns=dict(vars(base))
    exec(compile(src.replace("30342","30220"),"<30220 lattice finite mixing>","exec"),ns)
    base.run=ns["run"]
    try:
        return signed.run(width,period,propagation_only)
    finally:
        base.run=original

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("width",type=int)
    p.add_argument("period",type=int)
    p.add_argument("--propagation",action="store_true")
    a=p.parse_args()
    print(json.dumps(run(a.width,a.period,a.propagation),indent=2))
