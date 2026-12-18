#!/usr/bin/env python3
"""Replay four certified Fourier envelopes in the finite mixing chain."""
import argparse
import json
import linecache
from fractions import Fraction as F
from inspect import getsource

import lau_density_grand33 as core
import lau_density_grand33_tapered_window as knot
import lau_density_wide_ridge_floor34 as ridge
from lau_density_balanced_prefix_floor34 import blended, upper


def patched(fn, pairs):
    src=getsource(fn)
    for old,new in pairs:
        assert src.count(old)==1, (fn.__name__,old)
        src=src.replace(old,new)
    label="<narrow-rank "+fn.__name__+">"
    linecache.cache[label]=(len(src),None,src.splitlines(keepends=True),label)
    scope={}
    exec(compile(src,label,"exec"),fn.__globals__,scope)
    return scope[fn.__name__]


def run(width, period, rank, propagation_only=False):
    assert rank in (8, 1, F(3,4))
    assert rank==1
    blended()
    c_cond, step, select = core.get_C_cond_iv, core.iv_layercake_step, knot.knot_choice
    try:
        core.get_C_cond_iv=lambda n: upper(n, c_cond)
        if rank!=8:
            h = "Iv.from_int(1)" if rank==1 else "Iv.from_frac(Fraction(3,4))"
            rest = "iv_pow_int(n_iv, -2)" if rank==1 else "iv_pow_frac(n_iv, Fraction(-3,2))"
            opt = 'iv_pow_int"](n,-2)' if rank==1 else 'iv_pow_frac"](n,F(-3,2))'
            core.iv_layercake_step=patched(step, [("Iv.from_int(8) * N_up", h+" * N_up"),
                                                 ("iv_pow_int(n_iv, -16)",rest),
                ("    Lam = iv_pow_frac(Iv.from_int(DF_int) / sd_lo, A_frac)",
                 "    Lam = iv_pow_frac(Iv.from_int(DF_int) / sd_lo, A_frac)\n"
                 "    extra = iv_pow_frac(Iv.from_int(61620) / sd_lo, Fraction(789,500))\n"
                  "    if extra.hi_iv().le_iv(Lam.hi_iv()): Lam = extra\n"
                 "    alt = iv_pow_frac(Iv.from_int(44542) / sd_lo, Fraction(77,50))\n"
                  "    if alt.hi_iv().le_iv(Lam.hi_iv()): Lam = alt\n"
                 "    joint = iv_pow_frac(Iv.from_int(30342) / sd_lo, Fraction(153,100))\n"
                 "    if joint.hi_iv().le_iv(Lam.hi_iv()): Lam = joint")])
            knot.knot_choice=patched(select,[('iv_pow_int"](n,-16)',opt)])
        return ridge.run(width, propagation_only=propagation_only, D0=period, sub36=True)
    finally:
        core.get_C_cond_iv, core.iv_layercake_step, knot.knot_choice = c_cond, step, select


if __name__ == "__main__":
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("width",type=int)
    cli.add_argument("period",type=int)
    cli.add_argument("--rank",type=F,default=F(1))
    cli.add_argument("--propagation",action="store_true")
    a=cli.parse_args()
    print(json.dumps(run(a.width,a.period,a.rank,a.propagation),indent=2))
