#!/usr/bin/env python3
"""Exact transfer of the refined 617162931 Fourier witness to the retuned quartic census."""
import json
from fractions import Fraction as F
from math import floor
from pathlib import Path

from lau_density_fixed_suffix_mass_transfer import log_interval


def certificate():
    root = Path(__file__).resolve().parents[1]
    cert = json.loads((root / "results/lau-density-fclosing-inserted-grid-617162931.json").read_text())
    s, p = cert["seed"], cert["propagation"]
    ell, k, d = int(s["short_window"]), int(s["k"]), int(p["d0"])
    assert (ell,k,d,s["projection"],s["credit"]) == (617162867,159295245521,225731154000,496044658,417769990)
    assert (p["D0"], p["delta_1"], p["Jc"], p["B_bits"], p["C_acc"], p["C_ord"]) == ("200950000000","24781154000",1431,139,170,439)
    assert F(s["actual_top_debit"]) < 3
    assert F(int(s["low_shell_surplus_units"]), 2**80) > 36
    delta = F(s["tail_charged_gate_floor"])
    assert delta == F(97602528414666519715, 2**79) > 0
    log3 = F(109861228, 10**8)
    r = F(3**67, 4900000000*2**74)
    assert log_interval(F(3), n=20)[0] > log3 and r > 1
    x = delta*log3
    v = 1/(r*(1+x+x*x/2))
    a, m = k-2, k-5
    reserve = 1-v-F(730*m*16,2**61)
    assert reserve > F(1,1024)
    l2,u2 = log_interval(F(2))
    l32,u32 = log_interval(F(3,2))
    lo,hi = 1+l32/u2,1+u32/l2
    Q = a*ell-k-206
    f = floor(Q*lo)
    assert f == floor(Q*hi) and Q*lo-f > F(1,5)
    b_discount = floor(k*lo)
    assert b_discount == floor(k*hi) == 252476990693
    R = a-14+f
    assert F(1147,1000)**5 < 2 and 10 <= R < 2**71
    assert F(7,250)*2**10 > 1
    mass = F(947473,10**18)
    assert F(p["Z_final_lo"])-F(p["fix_4_4_T_Jc_ub"]) > mass
    K = F(53,100)*8*F(125992105,10**8)*F(77,80)*F(439557,500000)*F(14103,15625)+F(14103,15625)**-3
    assert 85*F(55,2)*F(1057,1024)*2**87*F(9,28)*mass**2/K**2 > F(36406,10)
    ko = 159262841572
    assert 4*k+1 < 6*(ko-2)
    assert 3**4 > 2**6
    assert 4*k+1 < 2**41 and 3**15601 < 2**24727
    assert 41+F(24727*ell,15601) < 2**30
    return dict(width=ell,k=k,delta=str(delta),pair_overlap_scale="4*2^-30",
                H=0,legal_mass_lower="q/1024",
                Q=Q,R=R,height_log2_discount=b_discount,
                nonperiodic_seed_factor="55/2",annular_coefficient="36406/10",
                log2_addend=158,log2_denominator_ratio_vs_377="<2^-5")


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
