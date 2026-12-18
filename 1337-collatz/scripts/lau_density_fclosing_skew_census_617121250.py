#!/usr/bin/env python3
"""Exact transfer of the refined 617121250 Fourier witness to the two-bin phase survival and short-clock reserve of §411."""
import json
from fractions import Fraction as F
from math import floor
from pathlib import Path

from lau_density_fixed_suffix_mass_transfer import log_interval


def certificate():
    root = Path(__file__).resolve().parents[1]
    cert = json.loads((root / "results/lau-density-fclosing-adaptive-halfsteps-617121250.json").read_text())
    s, p = cert["seed"], cert["propagation"]
    ell, k, d = int(s["short_window"]), int(s["k"]), int(p["d0"])
    assert (ell,k,d,s["projection"],s["credit"]) == (617121186,159282923118,225708238272,496011157,417758729)
    assert (p["D0"], p["delta_1"], p["Jc"], p["B_bits"], p["C_acc"], p["C_ord"]) == ("200929600000","24778638272",1431,139,170,439)
    assert F(p["fix_4_5_C_acc_ub"]) < F(16981,100)
    assert F(p["fix_4_5_C_ord_ub"]) < F(43895,100)
    assert F(p["prop_7_1_linear_excess_ub"]) < F(1,10**12)
    assert F(s["actual_top_debit"]) < F(29084,10000)
    assert 3**29084*2000**10000 < 48831**10000
    assert F(int(s["low_shell_surplus_units"]), 2**80) > 36
    delta = F(s["tail_charged_gate_floor"])
    assert delta == F(104428505405499527133, 2**80) > 0
    log3 = F(109861228, 10**8)
    r = F(3**67, 4900000000*2**74)
    assert log_interval(F(3), n=20)[0] > log3 and r > 1
    x = delta*log3
    v = 1/(r*(1+x+x*x/2+x**3/6+x**4/24))
    a, m = k-2, k-5
    h = 111175005638
    sigma = F(h,2**34)
    reserve = 1-v-F( (1+v*F(48831,2000)**2)*m,2**61)*sigma**2
    assert reserve > F(3,2**50)
    l2,u2 = log_interval(F(2))
    l32,u32 = log_interval(F(3,2))
    lo,hi = 1+l32/u2,1+u32/l2
    Q = a*ell-k-206
    f = floor(Q*lo)
    assert f == floor(Q*hi) and Q*lo-f > F(993,1000)
    b_discount = floor(k*lo)
    assert b_discount == floor(k*hi) == 252457460147
    R = a-53+f
    assert F(199,100)**1000 < 2**993 and 10 <= R < 2**71
    assert (36*F(199,100)-F(7163,100))*2**10 > 1
    mass = F(1226849,10**21)
    assert F(p["Z_final_lo"])-F(p["fix_4_4_T_Jc_ub"]) > mass
    K = F(18334247,5000000)
    assert 85*F(7163,100)*F(1057,1024)*2**87*F(9,28)*mass**2/K**2 > F(349928,10**7)
    assert F(349928)*(1+F(37017,2**24)) > 350700
    ko = 159152736600
    assert 1-v-F( (1+v*F(48831,2000)**2)*m,2**61)*(sigma+F(1,2**34))**2 < 0
    assert 3**50 > 2**79
    assert 4*k+1 < 6*(ko-2)
    assert 4*k+1 < 2**41 and 3**15601 < 2**24727
    assert 41+F(24727*ell,15601) < 2**30
    return dict(width=ell,k=k,delta=str(delta),pair_overlap_scale="111175005638*2^-64",
                H=0,legal_mass_lower="3q/2^50",
                Q=Q,R=R,height_log2_discount=b_discount,
                nonperiodic_seed_factor="7163/100",annular_coefficient="349928/10000000", uniform_after_siblings="350700/10000000",
                log2_addend=158,log2_denominator_ratio_vs_previous="<2^-78")


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
