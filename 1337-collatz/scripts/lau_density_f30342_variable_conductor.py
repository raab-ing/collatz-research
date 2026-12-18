#!/usr/bin/env python3
"""Replay the distinct finite-conductor lag controls."""
import argparse
import json

import lau_density_f30342_floor34 as base
import lau_density_f30342_signed_nested as signed
import lau_density_variable_conductor_ridge as ridge


def run(width, period, propagation_only=True):
    old=base.ridge
    base.ridge=ridge
    try:
        return signed.run(width,period,propagation_only)
    finally:
        base.ridge=old


def controls():
    out=[]
    for period,r in ((190_000_000_000,18),(200_000_000_000,22)):
        try:
            run(620_000_000,period)
        except AssertionError as error:
            message=str(error)
            expected="H24 Tier 1C with segmented terminal clocks: ODE failed at r="+str(r)
            if message!=expected:
                raise
            out.append(dict(D0=period,delta_1=95*period//1000,stage=r,outcome="finite ODE discriminant not positive"))
        else:
            raise ArithmeticError("control unexpectedly reached positive terminal mass")
    return dict(K_ratio="3/2 until the infinite handoff", entrance_decrement="260/100000",controls=out)


if __name__=="__main__":
    print(json.dumps(controls(),indent=2))
