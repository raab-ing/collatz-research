#!/usr/bin/env python3
"""Exact small-reserve and §353 census arithmetic at physical width 617164686."""
import json
from fractions import Fraction as F
from math import floor
from pathlib import Path

from lau_density_fixed_suffix_mass_transfer import log_interval


def certificate():
    p = Path(__file__).resolve().parents[1] / "results/lau-density-fclosing-centered-fixed-suffix-617164750.json"
    data = json.loads(p.read_text())
    s, prop = data["seed"], data["propagation"]
    ell, k, d = int(s["short_window"]), int(s["k"]), int(prop["d0"])
    assert (ell,k,d,s["projection"],s["credit"]) == (617164686,158389681011,225731154000,493731753,417105795)
    assert (prop["B_bits"],prop["C_acc"],prop["C_ord"]) == (139,170,439)
    assert F(s["actual_top_debit"])<3
    assert F(s["tail_charged_gate_floor"])>F(3,50000)
    assert F(s["low_shell_surplus_units"])/2**80>36
    r=F(3**67,4900000000*2**74)
    log3,_=log_interval(F(3),n=20)
    assert r>1 and log3>F(109861228,10**8)
    x=F(3,50000)*F(109861228,10**8)
    v=1/(r*(1+x+x*x/2+x*x*x/6))
    m,a=k-5,k-2
    assert 1-v-F(730*m*5**2,2**61)-F(28,200000)>F(1,4096)
    assert 1-v-F(730*m*6**2,2**61)-F(28,200000)<0
    l2,u2=log_interval(F(2))
    l32,u32=log_interval(F(3,2))
    lo,hi=1+l32/u2,1+u32/l2
    Q=a*ell-k-206
    f=floor(Q*lo)
    R=a-12+f
    assert f==floor(Q*hi)==154934074726749711063
    assert floor(k*lo)==floor(k*hi)==251041704903
    assert Q*lo-f>F(7,10) and 2**7*5**10>8**10 and R>=7
    mass=F(947473,10**18)
    assert F(prop["Z_final_lo"])-F(prop["fix_4_4_T_Jc_ub"])>mass
    mult=85*F(239,100)*F(1057,1024)*2**87*F(9,28)*F(5,13)**2*mass**2
    assert mult>1380
    assert 617165436-ell==750 and 4*k+1<6*(158204423301-2)
    assert 3**665>2**1054 and 3**12>2**19 and 3>2 and 750==665+7*12+1
    assert 4*k+1<2**41 and 3**15601<2**24727 and 41+F(24727*ell,15601)<2**30
    return dict(width=ell,k=k,delta_lower="3/50000",pair_overlap_scale="5*2^-30",
                end_strip_scale="1/200000",legal_mass_lower="q/4096",Q=Q,R=R,
                height_log2_discount=251041704903,annular_multiplier=1380,
                log2_addend=168,denominator_log2_ratio_vs_353="<2^-1187")


if __name__=="__main__":
    print(json.dumps(certificate(),indent=2))
