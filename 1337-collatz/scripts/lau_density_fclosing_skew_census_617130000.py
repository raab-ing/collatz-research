#!/usr/bin/env python3
"""Exact transfer of the refined 617130000 Fourier witness to the finite ladder census of §386."""
import json
from fractions import Fraction as F
from math import floor
from pathlib import Path

from lau_density_fixed_suffix_mass_transfer import log_interval


def certificate():
    root = Path(__file__).resolve().parents[1]
    cert = json.loads((root / "results/lau-density-fclosing-skew-period-617130000.json").read_text())
    s, p = cert["seed"], cert["propagation"]
    ell, k, d = int(s["short_window"]), int(s["k"]), int(p["d0"])
    assert (ell,k,d,s["projection"],s["credit"]) == (617129936,158339766305,225712057560,496018190,417276238)
    assert (p["D0"], p["delta_1"], p["Jc"], p["B_bits"], p["C_acc"], p["C_ord"]) == ("200933000000","24779057560",1431,139,170,439)
    assert F(s["actual_top_debit"]) < 3
    assert F(int(s["low_shell_surplus_units"]), 2**80) > 36
    delta = F(s["tail_charged_gate_floor"])
    assert delta == F(1423117319459073207249, 2**78) > 0
    log3 = F(109861228, 10**8)
    r = F(3**67, 4900000000*2**74)
    assert log_interval(F(3), n=20)[0] > log3 and r > 1
    x = delta*log3
    v = 1/(r*(1+x+x*x/2))
    a, m = k-2, k-5
    sigma = F(72691,6250)
    reserve = 1-v-F(730*m,2**61)*sigma**2
    assert reserve > F(1,2**29)
    l2,u2 = log_interval(F(2))
    l32,u32 = log_interval(F(3,2))
    lo,hi = 1+l32/u2,1+u32/l2
    Q = a*ell-k-206
    f = floor(Q*lo)
    assert f == floor(Q*hi) and Q*lo-f > F(13,100)
    b_discount = floor(k*lo)
    assert b_discount == floor(k*hi) == 250962591966
    R = a-33+f
    assert F(109,100)**100 < 2**13 and 10 <= R < 2**71
    assert (24*F(109,100)-F(261,10))*2**10 > 1
    mass = F(482424,10**19)
    assert F(p["Z_final_lo"])-F(p["fix_4_4_T_Jc_ub"]) > mass
    K = F(2110281,500000)
    assert 85*F(261,10)*F(1057,1024)*2**87*F(9,28)*mass**2/K**2 > F(372,25)
    ko = 158116675020
    assert m*(sigma-11)/2**30 > 90
    assert 3**5000 > 2**7924
    assert 4*k+1 < 6*(ko-2)
    assert 3**15000 > 2**23774
    assert 4*k+1 < 2**41 and 3**15601 < 2**24727
    assert 41+F(24727*ell,15601) < 2**30
    return dict(width=ell,k=k,delta=str(delta),pair_overlap_scale="(72691/6250)*2^-30",
                H=0,legal_mass_lower="q/2^29",
                Q=Q,R=R,height_log2_discount=b_discount,
                nonperiodic_seed_factor="261/10",annular_coefficient="372/25",
                log2_addend=158,log2_denominator_ratio_vs_previous="<2^-7923",
                log2_denominator_ratio_vs_391="<2^-23773")


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
