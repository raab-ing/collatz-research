#!/usr/bin/env python3
"""Replay a signed-atom bound for the infinite geometric degree debit."""
from inspect import getsource
from fractions import Fraction
import json
import sys

import lau_density_grand33_extend510_shift_q36_t32late40_569993_1235051000 as ref


def run(width=1235050000, D0=569993000000, slope=27000, propagation_only=True):
    assert D0 in (569993000000, 569992000000)
    edits = []
    for old, new in ref.BOOT:
        if "alpha_tail_sum =" in old:
            for a, b in [
                ("Iv.from_frac(Fraction(1,100)))\n    assert log_dJ1_iv",
                 "Iv.from_frac(Fraction(1,128)))\n    assert log_dJ1_iv"),
                ("Iv.from_int(2)*w_half_iv*ff*iv_pow_frac(d_J1_iv,Fraction(-17,20))",
                 "w_half_iv*d_J1_iv.sqrt()/log_dJ1_iv*iv_pow_frac(d_J1_iv,Fraction(-17,20))"),
                ("deg_b0/(one-r_beta_exact)", "deg_b0/(one-r_deg)"),
                ("    beta_tail_sum = ", "    r_deg = iv_pow_frac(g_lo,Fraction(-7,20)).hi_iv()\n    assert r_deg.lt(one)\n    beta_tail_sum = "),
            ]:
                assert new.count(a) == 1, a
                new = new.replace(a, b)
        edits.append((old, new))
    assert 9*108**2*100 < 6*171*107**2
    assert 255*402 > 1024*100
    assert Fraction(289,96) < Fraction(402,100)*Fraction(85,100)
    d1 = D0*12332//100000
    source = getsource(ref.certificate)
    for a, b in [
        ("569_993_000_000", f"{D0:_}"),
        ("640284536760", str(D0+d1)),
        ("F(27,100), F(1)", f"F({slope},100000), F(1)"),
    ]:
        assert source.count(a) == 1, a
        source = source.replace(a, b)
    scope = dict(vars(ref),BOOT=edits)
    exec(compile(source,"<signed geometric degree replay>","exec"),scope)
    result = scope["certificate"](width, propagation_only=propagation_only, initial=200)
    return dict(slope_numerator=slope,slope_denominator=100000,result=result)


if __name__ == "__main__":
    args = [int(x) for x in sys.argv[1:] if x != "--full"]
    print(json.dumps(run(*args,propagation_only="--full" not in sys.argv),indent=2))
