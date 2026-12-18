#!/usr/bin/env python3
"""Replay the Fourier-261490 ridge, optionally with the §251 mixing floor."""
from inspect import getsource
import json
import sys
from fractions import Fraction
import lau_density_grand33_extend510_shift_q36_t32late40_569993_1235051000 as ref

import lau_density_projection_frontier as frontier
import lau_density_grand33 as core
from lau_density_balanced_prefix_sub36 import certificate as certify_floor
MINIMUM=2**35
def get_edit():
    def edit(src):
        anchor = "        unit = 2**80\n        d_plus_two,H=d+2,d+kstar\n"
        assert src.count(anchor) == 1
        src = src.replace(anchor, anchor + "        depths=(*depths,L+1)\n")
        anchor = "            for v in range(start,(H-1)//D+1):\n"
        assert src.count(anchor) == 1
        src = src.replace(anchor, """            if D==L+1:
                # Modulus <=1 on every projected cell: zero ternary saving.
                bars[D]=(start,[0]*((H-1)//D+1-start))
                continue
""" + anchor)
        anchor = "1+(L-60)*p//100 for p in (71,73,75,77,79,81)"
        assert src.count(anchor)==1
        src=src.replace(anchor,"1+(L-60)*p//200 for p in (136,142,146,150,154,156,157,158,159,160,161,162,163,164,166,168,170,174,178)")
        return frontier.edit(src)
    return edit

edit=get_edit()


def signed_edits():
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
    return edits

def run(width, propagation_only=False, D0=557500000000, sub36=False):
    source=getsource(ref.certificate)
    for a,b in [
        ("569_993_000_000", f"{D0:_}"),
        ("640284536760",str(D0+D0*12332//100000)),
        ("F(27,100), F(1)", "F(27022,100000), F(1)"),
        ('"F(112333,100000)"','"F(112340,100000)"'),
        ("400000000000000,110", "10000000000000000,120"),
        ("267293", "261490"),
    ]:
        assert source.count(a)==1,a
        source=source.replace(a,b)
    anchor="    scope=dict(vars(base)"
    assert source.count(anchor)==1
    source=source.replace(anchor,"    src = edit(src)\n"+anchor)
    source=source.replace("16385*(unit//512)","32767*(unit//1024)").replace("Fraction(16385,512)","Fraction(32767,1024)")
    if sub36:
        cover = certify_floor()
        assert Fraction(cover["cover_C_cond_max_upper"]) < 2
        atom = "    atom = getsource(original)"
        assert source.count(atom) == 1
        source = source.replace(atom, atom + (
            '\n    assert atom.count("d>=2**36") == 1'
            '\n    atom = atom.replace("d>=2**36", "d>=2**35")'
        ))
    scope=dict(vars(ref),edit=edit,BOOT=signed_edits())
    exec(compile(source,"<569992 growth ridge>","exec"),scope)
    old_floor = core.N0_MIN
    try:
        if sub36:
            core.N0_MIN = MINIMUM
        return scope["certificate"](width, propagation_only=propagation_only, initial=200)
    finally:
        core.N0_MIN = old_floor

if __name__=="__main__":
    argv=[int(s) for s in sys.argv[1:] if s not in ("--propagation","--sub36")]
    print(json.dumps(run(argv[0],propagation_only="--propagation" in sys.argv,D0=argv[1] if len(argv)>1 else 557500000000, sub36="--sub36" in sys.argv),indent=2))
