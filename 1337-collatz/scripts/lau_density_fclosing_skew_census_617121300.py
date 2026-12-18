#!/usr/bin/env python3
"""Exact transfer of the refined 617121300 Fourier witness to the phase survival and sibling census of §409."""
import json
from fractions import Fraction as F
from math import floor
from pathlib import Path

from lau_density_fixed_suffix_mass_transfer import log_interval


def certificate():
    root = Path(__file__).resolve().parents[1]
    cert = json.loads((root / "results/lau-density-fclosing-adaptive-halfsteps-617121300.json").read_text())
    s, p = cert["seed"], cert["propagation"]
    ell, k, d = int(s["short_window"]), int(s["k"]), int(p["d0"])
    assert (ell,k,d,s["projection"],s["credit"]) == (617121236,159152736600,225708238272,496011197,417703680)
    assert (p["D0"], p["delta_1"], p["Jc"], p["B_bits"], p["C_acc"], p["C_ord"]) == ("200929600000","24778638272",1431,139,170,439)
    assert F(s["actual_top_debit"]) < F(29084,10000)
    assert 3**29084*2000**10000 < 48831**10000
    assert F(int(s["low_shell_surplus_units"]), 2**80) > 36
    delta = F(s["tail_charged_gate_floor"])
    assert delta == F(624885555355813808014693, 2**80) > 0
    log3 = F(109861228, 10**8)
    r = F(3**67, 4900000000*2**74)
    assert log_interval(F(3), n=20)[0] > log3 and r > 1
    x = delta*log3
    v = 1/(r*(1+x+x*x/2+x**3/6+x**4/24))
    a, m = k-2, k-5
    h = 2341907404118
    sigma = F(h,2**34)
    reserve = 1-v-F( (1+v*F(48831,2000)**2)*m,2**61)*sigma**2
    assert reserve > F(9,2**45)
    l2,u2 = log_interval(F(2))
    l32,u32 = log_interval(F(3,2))
    lo,hi = 1+l32/u2,1+u32/l2
    Q = a*ell-k-206
    f = floor(Q*lo)
    assert f == floor(Q*hi) and Q*lo-f > F(5,14)
    b_discount = floor(k*lo)
    assert b_discount == floor(k*hi) == 252251119398
    R = a-46+f
    assert F(32,25)**14 < 32 and 10 <= R < 2**71
    assert (27*F(32,25)-F(69,2))*2**10 > 1
    mass = F(1226849,10**21)
    assert F(p["Z_final_lo"])-F(p["fix_4_4_T_Jc_ub"]) > mass
    K = F(18345689,5000000)
    assert 85*F(69,2)*F(1057,1024)*2**87*F(9,28)*mass**2/K**2 > F(168329,10**7)
    assert F(168329)*(1+F(37017,2**28)) > 168352
    ko = 159000778313
    assert 1-v-F( (1+v*F(48831,2000)**2)*m,2**61)*(sigma+F(1,2**34))**2 < 0
    assert 3**200 > 2**316
    assert 4*k+1 < 6*(ko-2)
    assert 4*k+1 < 2**41 and 3**15601 < 2**24727
    assert 41+F(24727*ell,15601) < 2**30
    return dict(width=ell,k=k,delta=str(delta),pair_overlap_scale="2341907404118*2^-64",
                H=0,legal_mass_lower="9q/2^45",
                Q=Q,R=R,height_log2_discount=b_discount,
                nonperiodic_seed_factor="69/2",annular_coefficient="168329/10000000", uniform_after_siblings="168352/10000000",
                log2_addend=158,log2_denominator_ratio_vs_previous="<2^-315")


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
