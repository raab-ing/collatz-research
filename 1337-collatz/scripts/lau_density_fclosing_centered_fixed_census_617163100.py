#!/usr/bin/env python3
"""Exact small-reserve and §357 census arithmetic at physical width 617163036."""
import json
from fractions import Fraction as F
from math import factorial, floor
from pathlib import Path

from lau_density_fixed_suffix_mass_transfer import log_interval


def certificate():
    p = Path(__file__).resolve().parents[1] / "results/lau-density-fclosing-centered-fixed-suffix-617163100.json"
    data = json.loads(p.read_text())
    s, prop = data["seed"], data["propagation"]
    ell, k, d = int(s["short_window"]), int(s["k"]), int(prop["d0"])
    assert (ell,k,d,s["projection"],s["credit"]) == (617163036,159292003588,225731154000,493730433,417546800)
    assert (prop["B_bits"],prop["C_acc"],prop["C_ord"]) == (139,170,439)
    assert F(s["actual_top_debit"])<3
    assert F(s["tail_charged_gate_floor"])>F(15,100000)
    assert F(s["low_shell_surplus_units"])/2**80>36
    r=F(3**67,4900000000*2**74)
    log3,log3_up=log_interval(F(3),n=20)
    assert r>1 and log3>F(109861228,10**8)
    assert log3_up<F(109861229,10**8)
    x=F(15,100000)*F(109861228,10**8)
    v=1/(r*sum(x**j/factorial(j) for j in range(10)))
    m,a=k-5,k-2
    assert 1-v-F(730*m*5**2,2**61)-F(28,100000)>F(1,4096)
    assert 1-v-F(730*m*6**2,2**61)-F(28,100000)<0
    l2,u2=log_interval(F(2))
    l32,u32=log_interval(F(3,2))
    lo,hi=1+l32/u2,1+u32/l2
    Q=a*ell-k-206
    f=floor(Q*lo)
    R=a-12+f
    assert f==floor(Q*hi)==155816294647502957281
    assert floor(k*lo)==floor(k*hi)==252471852351
    assert Q*lo-f>F(1,2) and 2*1500**2>2121**2 and R>=10
    mass=F(947473,10**18)
    assert F(prop["Z_final_lo"])-F(prop["fix_4_4_T_Jc_ub"])>mass
    mult=85*F(53,25)*F(1057,1024)*2**87*F(9,28)*F(100,273)**2*mass**2
    assert mult>1114
    assert 617163136-ell==100 and 4*k+1<6*(159125104437-2)
    assert 3**53>2**84 and 3**47>2**74 and 100==53+47
    assert 4*k+1<2**41 and 3**15601<2**24727 and 41+F(24727*ell,15601)<2**30
    return dict(width=ell,k=k,delta_lower="15/100000",pair_overlap_scale="5*2^-30",
                end_strip_scale="1/100000",legal_mass_lower="q/4096",Q=Q,R=R,
                height_log2_discount=252471852351,annular_multiplier=1114,
                log2_addend=164,denominator_log2_ratio_vs_357="<2^-157")


if __name__=="__main__":
    print(json.dumps(certificate(),indent=2))
