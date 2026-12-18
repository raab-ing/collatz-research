#!/usr/bin/env python3
"""Exact two-short-gap and §349 census arithmetic on the narrow centered witness."""
import json
from fractions import Fraction as F
from math import floor
from pathlib import Path

from lau_density_fixed_suffix_mass_transfer import log_interval


def certificate():
    root = Path(__file__).resolve().parents[1]
    data = json.loads((root / "results/lau-density-fclosing-centered-fixed-suffix.json").read_text())
    s, p = data["seed"], data["propagation"]
    ell, k, d = int(s["short_window"]), int(s["k"]), int(p["d0"])
    assert (ell, k, d, s["projection"], s["credit"]) == (617165436, 158204423301, 225731154000, 493732353, 417058998)
    assert int(p["D0"]) == 200950000000
    assert (p["B_bits"],p["C_acc"],p["C_ord"]) == (139,170,439)
    assert F(s["actual_top_debit"]) < 3
    delta = F(s["tail_charged_gate_floor"])
    assert delta > F(3,125)
    assert F(s["low_shell_surplus_units"])/2**80 > 36
    assert s["cap9_credit"] == s["credit"]-7
    rho = F(3**67,4900000000*2**74)
    l3, _ = log_interval(F(3), n=20)
    assert l3>F(109861228,10**8)
    x = F(3,125)*F(109861228,10**8)
    v = 1/(rho*(1+x+x*x/2+x*x*x/6))
    a,m = k-2,k-5
    assert 1-v-F(730*m*22**2,2**61)-F(28,20000)>F(1,512)
    assert 1-v-F(730*m*23**2,2**61)-F(28,20000)<0
    ln2_lo,ln2_hi = log_interval(F(2))
    h,j = log_interval(F(3,2))
    lo,hi = 1+h/ln2_hi,1+j/ln2_lo
    Q = a*ell-k-206
    f = floor(Q*lo)
    R = a-9+f
    assert f == floor(Q*hi) == 154753046867036385128
    assert floor(k*lo) == floor(k*hi) == 250748078380
    assert Q*lo-f > F(3,10) and 2**3*50**10>61**10 and R >= 7
    mass = F(947473,10**18)
    assert F(p["Z_final_lo"])-F(p["fix_4_4_T_Jc_ub"])>mass
    ann = F(1057,1024)*2**82*F(9,28)*F(100,53)**2*mass**2
    assert 85*F(91,50)*ann>790
    assert 4*k+1<6*(159155332506-2) and 617165900-ell==464
    assert 3**12>2**19 and 3**8>2**12 and 464==38*12+8
    assert 4*k+1<2**41 and 3**15601<2**24727 and 41+F(24727*ell,15601)<2**30
    return dict(width=ell,k=k,delta_lower="3/125",overlap_scale="22*2^-30",
                terminal_scale="1/20000", selector_legal_mass_lower="q/512",
                Q=Q,R=R,height_log2_discount=250748078380,
                annular_multiplier=790,log2_addend=211,
                denominator_log2_ratio_vs_349="<2^-733")


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
