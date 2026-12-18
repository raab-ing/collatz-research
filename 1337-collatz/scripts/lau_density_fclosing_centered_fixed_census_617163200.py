#!/usr/bin/env python3
"""Exact small-reserve and §355 census arithmetic at physical width 617163136."""
import json
from fractions import Fraction as F
from math import factorial, floor
from pathlib import Path

from lau_density_fixed_suffix_mass_transfer import log_interval


def certificate():
    p = Path(__file__).resolve().parents[1] / "results/lau-density-fclosing-centered-fixed-suffix-617163200.json"
    data = json.loads(p.read_text())
    s, prop = data["seed"], data["propagation"]
    ell, k, d = int(s["short_window"]), int(s["k"]), int(prop["d0"])
    assert (ell,k,d,s["projection"],s["credit"]) == (617163136,159125104437,225731154000,493730513,417443184)
    assert (prop["B_bits"],prop["C_acc"],prop["C_ord"]) == (139,170,439)
    assert F(s["actual_top_debit"])<3
    assert F(s["tail_charged_gate_floor"])>F(61,100)
    assert F(s["low_shell_surplus_units"])/2**80>36
    r=F(3**67,4900000000*2**74)
    log3,log3_up=log_interval(F(3),n=20)
    assert r>1 and log3>F(109861228,10**8)
    assert log3_up<F(109861229,10**8)
    x=F(61,100)*F(109861228,10**8)
    v=1/(r*sum(x**j/factorial(j) for j in range(10)))
    m,a=k-5,k-2
    assert 1-v-F(730*m*95**2,2**61)-F(28,10000)>F(1,32)
    assert 1-v-F(730*m*99**2,2**61)-F(28,10000)<0
    l2,u2=log_interval(F(2))
    l32,u32=log_interval(F(3,2))
    lo,hi=1+l32/u2,1+u32/l2
    Q=a*ell-k-206
    f=floor(Q*lo)
    R=a-5+f
    assert f==floor(Q*hi)==155653062412096934972
    assert floor(k*lo)==floor(k*hi)==252207323455
    assert Q*lo-f>F(11,20) and 2**11*50**20>73**20 and R>=7
    mass=F(947473,10**18)
    assert F(prop["Z_final_lo"])-F(prop["fix_4_4_T_Jc_ub"])>mass
    mult=85*F(109,50)*F(1057,1024)*2**87*F(9,28)*F(100,341)**2*mass**2
    assert mult>734
    assert 617163536-ell==400 and 4*k+1<6*(158816597970-2)
    assert 3**53>2**84 and 3**29>2**45 and 400==7*53+29
    assert 4*k+1<2**41 and 3**15601<2**24727 and 41+F(24727*ell,15601)<2**30
    return dict(width=ell,k=k,delta_lower="61/100",pair_overlap_scale="95*2^-30",
                end_strip_scale="1/10000",legal_mass_lower="q/32",Q=Q,R=R,
                height_log2_discount=252207323455,annular_multiplier=734,
                log2_addend=164,denominator_log2_ratio_vs_355="<2^-632")


if __name__=="__main__":
    print(json.dumps(certificate(),indent=2))
