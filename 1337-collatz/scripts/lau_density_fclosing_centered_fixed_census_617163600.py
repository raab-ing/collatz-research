#!/usr/bin/env python3
"""Exact small-reserve and §353 census arithmetic at physical width 617163536."""
import json
from fractions import Fraction as F
from math import floor
from pathlib import Path

from lau_density_fixed_suffix_mass_transfer import log_interval


def certificate():
    p = Path(__file__).resolve().parents[1] / "results/lau-density-fclosing-centered-fixed-suffix-617163600.json"
    data = json.loads(p.read_text())
    s, prop = data["seed"], data["propagation"]
    ell, k, d = int(s["short_window"]), int(s["k"]), int(prop["d0"])
    assert (ell,k,d,s["projection"],s["credit"]) == (617163536,158816597970,225731154000,493730833,417308990)
    assert (prop["B_bits"],prop["C_acc"],prop["C_ord"]) == (139,170,439)
    assert F(s["actual_top_debit"])<3
    assert F(s["tail_charged_gate_floor"])>F(17,10000)
    assert F(s["low_shell_surplus_units"])/2**80>36
    r=F(3**67,4900000000*2**74)
    log3,log3_up=log_interval(F(3),n=20)
    assert r>1 and log3>F(109861228,10**8)
    assert log3_up<F(109861229,10**8)
    v1024=1/(r*(1-F(109861229,10**8*1024)))
    v680=1/(r*(1-F(109861229,10**8*680)))
    assert 1-v1024-F(730*d*2**2,2**61)-F(28,300000)>F(1,8192)
    assert 1-v680-F(730*d,2**67)-F(28,4000000)>F(1,262144)
    x=F(17,10000)*F(109861228,10**8)
    v=1/(r*(1+x+x*x/2+x*x*x/6))
    m,a=k-5,k-2
    assert 1-v-F(730*m*7**2,2**61)-F(28,100000)>F(1,2048)
    assert 1-v-F(730*m*8**2,2**61)-F(28,100000)<0
    l2,u2=log_interval(F(2))
    l32,u32=log_interval(F(3,2))
    lo,hi=1+l32/u2,1+u32/l2
    Q=a*ell-k-206
    f=floor(Q*lo)
    R=a-11+f
    assert f==floor(Q*hi)==155351388112184955987
    assert floor(k*lo)==floor(k*hi)==251718352274
    assert Q*lo-f>F(4,7) and 2**4*25**7>37**7 and R>=7
    mass=F(947473,10**18)
    assert F(prop["Z_final_lo"])-F(prop["fix_4_4_T_Jc_ub"])>mass
    mult=85*F(221,100)*F(1057,1024)*2**87*F(9,28)*F(5,13)**2*mass**2
    assert mult>1280
    assert 617165436-ell==1900 and 4*k+1<6*(158204423301-2)
    assert 3**53>2**84 and 3**45>2**71 and 1900==35*53+45
    assert 4*k+1<2**41 and 3**15601<2**24727 and 41+F(24727*ell,15601)<2**30
    return dict(width=ell,k=k,delta_lower="17/10000",pair_overlap_scale="7*2^-30",
                end_strip_scale="1/100000",legal_mass_lower="q/2048",Q=Q,R=R,
                height_log2_discount=251718352274,annular_multiplier=1280,
                log2_addend=168,denominator_log2_ratio_vs_353="<2^-3010")


if __name__=="__main__":
    print(json.dumps(certificate(),indent=2))
