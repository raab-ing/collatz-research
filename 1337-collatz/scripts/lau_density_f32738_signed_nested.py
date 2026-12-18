#!/usr/bin/env python3
"""Replay the centered density proof with convex-endpoint tilted-lattice Fourier envelopes."""
import argparse
import json
import lau_density_f30342_floor34 as base
import lau_density_f30342_signed_nested as signed

def run(width,period,propagation_only=False):
    original=base.patched
    def patched(fn,pairs):
        out=[]
        for old,new in pairs:
            if "Iv.from_int(30342)" in new:
                assert new.count("Iv.from_int(30342)")==1
                new=new.replace("Iv.from_int(30342)","Iv.from_int(30220)")
                assert new.count("Iv.from_int(44542)")==1
                new=new.replace("Iv.from_int(44542)","Iv.from_int(32738)")
            out.append((old,new))
        return original(fn,out)
    base.patched=patched
    try:
        return signed.run(width,period,propagation_only)
    finally:
        base.patched=original

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("width",type=int)
    p.add_argument("period",type=int)
    p.add_argument("--propagation",action="store_true")
    a=p.parse_args()
    print(json.dumps(run(a.width,a.period,a.propagation),indent=2))
