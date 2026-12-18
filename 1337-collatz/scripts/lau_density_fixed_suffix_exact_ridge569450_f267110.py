#!/usr/bin/env python3
"""Use the exact lost Fourier factor and a nineteen-depth all-short grid."""
from inspect import getsource
import json
import sys

import lau_density_grand33_scan_shift_q36_t31_569993_tail_charge as shared


source = getsource(shared.certificate)
for old, new in (
    ("(569_993_000_000)", "(569_450_000_000)"),
    ("640284536760", "639674574000"),
    ("400000000000000,110", "10000000000000000,120"),
    ('"2**110"','"2**120"'),
    ('"193","251"','"193","261"'),
    ("112333","112340"),
    ("267293","267110"),
    ('"F(27,100), F(1)"','"F(27022,100000), F(1)"'),
):
    assert old in source, old
    source=source.replace(old,new)

for old, new in (
    ('    src=src.replace(old_grid,"(67,69,71,73,75,77,79,81,83)")',
     '''    src=src.replace(old_grid,"(67,69,71,73,75,77,79,81,83)")
    old_formula = "(L-60)*p//100 for p in (67,69,71,73,75,77,79,81,83)"
    assert src.count(old_formula) == 1
    src=src.replace(old_formula, "(L-60)*p//200 for p in (134,138,142,146,150,154,156,157,158,159,160,161,162,163,164,166,170,174,178)")'''),
    ("        envs=[interval_data(xs,vs) for xs,vs in envs]",
     "        envs=[interval_data(xs,vs) for xs,vs in envs]\n        _, point_at = envs[0]\n        last_top_debit = point_at(xlo+1)-point_at(xlo)"),
    ("                A0,As=J*unit+p0-S0,ps-Ss",
     "                A0,As=J*unit+p0-S0-last_top_debit,ps-Ss"),
    ("+tail_gate*unit-S0", "-unit//1024-S0"),
    ("assert S-k*unit-(d//2+103)*unit+G*unit>tail_gate*unit",
     "G_corrected=(J*unit+p-S-last_top_debit)//unit\n        assert S-k*unit-(d//2+103)*unit+G_corrected*unit>-unit//1024"),
    ("credit=G,short_window",
     "credit=G_corrected,cap9_credit=G-9,actual_top_debit=str(Fraction(last_top_debit,unit)),short_window"),
    ("G*unit,unit)-9", "G_corrected*unit,unit)"),
    ("return k,G,S", "return k,G_corrected,S"),
):
    assert source.count(old) == 1, old
    source = source.replace(old, new)

from fractions import Fraction

signed = []
for old,new in shared.BOOT:
    if "alpha_tail_sum =" in old:
        for u,v in [
            ("Iv.from_frac(Fraction(1,100)))\n    assert log_dJ1_iv",
             "Iv.from_frac(Fraction(1,128)))\n    assert log_dJ1_iv"),
            ("Iv.from_int(2)*w_half_iv*ff*iv_pow_frac(d_J1_iv,Fraction(-17,20))",
             "w_half_iv*d_J1_iv.sqrt()/log_dJ1_iv*iv_pow_frac(d_J1_iv,Fraction(-17,20))"),
            ("deg_b0/(one-r_beta_exact)", "deg_b0/(one-r_deg)"),
            ("    beta_tail_sum = ", "    r_deg = iv_pow_frac(g_lo,Fraction(-7,20)).hi_iv()\n    assert r_deg.lt(one)\n    beta_tail_sum = "),
        ]:
            assert new.count(u)==1,u
            new=new.replace(u,v)
    signed.append((old,new))
assert 9*108**2*100<6*171*107**2 and 255*402>1024*100
assert Fraction(289,96)<Fraction(402,100)*Fraction(85,100)
scope = dict(vars(shared),BOOT=signed)
exec(compile(source, "<exact removed Fourier factor>", "exec"), scope)


def replay(width):
    try:
        return scope["certificate"](width, True, True, 2**36, 9)
    except AssertionError as exc:
        if not exc.args or not isinstance(exc.args[0], tuple) or exc.args[0][0] != "all-k raw peak":
            raise
        _, nominal, crossing, upper, pieces, raw_peak = exc.args[0]
        if raw_peak is None:
            raise
        raw, k, J = raw_peak
        return dict(nominal_width=nominal, actual_width=nominal-64,
                    selector_period=639674574000, crossing=crossing,
                    lower_depth=crossing-2**40, upper_depth=upper,
                    checked_shell_legal_pieces=pieces,
                    certified_envelope_raw_peak=raw, k_at_peak=k, J_at_peak=J)


if __name__ == "__main__":
    print(json.dumps(replay(int(sys.argv[1])), indent=2))
