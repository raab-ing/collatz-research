#!/usr/bin/env python3
"""Exact transfer of the refined 617160000 Fourier witness to the weighted-overshoot census of §382."""
import json
from fractions import Fraction as F
from math import floor
from pathlib import Path

from lau_density_fixed_suffix_mass_transfer import log_interval


def certificate():
    root = Path(__file__).resolve().parents[1]
    cert = json.loads((root / "results/lau-density-fclosing-retuned-period-617160000.json").read_text())
    s, p = cert["seed"], cert["propagation"]
    ell, k, d = int(s["short_window"]), int(s["k"]), int(p["d0"])
    assert (ell,k,d,s["projection"],s["credit"]) == (617159936,159098541646,225729469020,496042302,417624470)
    assert (p["D0"], p["delta_1"], p["Jc"], p["B_bits"], p["C_acc"], p["C_ord"]) == ("200948500000","24780969020",1431,139,170,439)
    assert F(s["actual_top_debit"]) < 3
    assert F(int(s["low_shell_surplus_units"]), 2**80) > 36
    delta = F(s["tail_charged_gate_floor"])
    assert delta == F(321712137804603991870427, 2**80) > 0
    log3 = F(109861228, 10**8)
    r = F(3**67, 4900000000*2**74)
    assert log_interval(F(3), n=20)[0] > log3 and r > 1
    x = delta*log3
    v = 1/(r*(1+x+x*x/2))
    a, m = k-2, k-5
    reserve = 1-v-F(730*m*9,2**53)
    assert reserve > F(1,8)
    l2,u2 = log_interval(F(2))
    l32,u32 = log_interval(F(3,2))
    lo,hi = 1+l32/u2,1+u32/l2
    Q = a*ell-k-206
    f = floor(Q*lo)
    assert f == floor(Q*hi) and Q*lo-f > F(1,3)
    b_discount = floor(k*lo)
    assert b_discount == floor(k*hi) == 252165222428
    R = a-7+f
    assert F(1259,1000)**3 < 2 and 10 <= R < 2**71
    assert F(2,125)*2**10 > 1
    mass = F(572673,10**18)
    assert F(p["Z_final_lo"])-F(p["fix_4_4_T_Jc_ub"]) > mass
    K = F(226099,50000)
    assert 85*F(151,5)*F(1057,1024)*2**87*F(9,28)*mass**2/K**2 > F(21137,10)
    ko = 158579463765
    assert 4*k+1 < 6*(ko-2)
    assert 3**2000 > 2**3169
    assert 4*k+1 < 2**41 and 3**15601 < 2**24727
    assert 41+F(24727*ell,15601) < 2**30
    return dict(width=ell,k=k,delta=str(delta),pair_overlap_scale="3*2^-26",
                H=0,legal_mass_lower="q/8",
                Q=Q,R=R,height_log2_discount=b_discount,
                nonperiodic_seed_factor="151/5",annular_coefficient="21137/10",
                log2_addend=158,log2_denominator_ratio_vs_382="<2^-3168")


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
