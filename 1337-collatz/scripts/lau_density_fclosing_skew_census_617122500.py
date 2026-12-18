#!/usr/bin/env python3
"""Exact transfer of the refined 617122500 Fourier witness to the finite ladder census of §386."""
import json
from fractions import Fraction as F
from math import floor
from pathlib import Path

from lau_density_fixed_suffix_mass_transfer import log_interval


def certificate():
    root = Path(__file__).resolve().parents[1]
    cert = json.loads((root / "results/lau-density-fclosing-adaptive-skew-period-617122500.json").read_text())
    s, p = cert["seed"], cert["propagation"]
    ell, k, d = int(s["short_window"]), int(s["k"]), int(p["d0"])
    assert (ell,k,d,s["projection"],s["credit"]) == (617122436,158832232372,225708687600,496012162,417542502)
    assert (p["D0"], p["delta_1"], p["Jc"], p["B_bits"], p["C_acc"], p["C_ord"]) == ("200930000000","24778687600",1431,139,170,439)
    assert F(s["actual_top_debit"]) < 3
    assert F(int(s["low_shell_surplus_units"]), 2**80) > 36
    delta = F(s["tail_charged_gate_floor"])
    assert delta == F(741691342116401039842361, 2**80) > 0
    log3 = F(109861228, 10**8)
    r = F(3**67, 4900000000*2**74)
    assert log_interval(F(3), n=20)[0] > log3 and r > 1
    x = delta*log3
    v = 1/(r*(1+x+x*x/2))
    a, m = k-2, k-5
    h = 1669505268747
    sigma = F(h,2**34)
    reserve = 1-v-F(730*m,2**61)*sigma**2
    assert reserve > F(1,2**43)
    l2,u2 = log_interval(F(2))
    l32,u32 = log_interval(F(3,2))
    lo,hi = 1+l32/u2,1+u32/l2
    Q = a*ell-k-206
    f = floor(Q*lo)
    assert f == floor(Q*hi) and Q*lo-f > F(49,50)
    b_discount = floor(k*lo)
    assert b_discount == floor(k*hi) == 251743132215
    R = a-47+f
    assert F(197,100)**50 < 2**49 and 10 <= R < 2**71
    assert (24*F(197,100)-F(4727,100))*2**10 > 1
    mass = F(260679,10**20)
    assert F(p["Z_final_lo"])-F(p["fix_4_4_T_Jc_ub"]) > mass
    K = F(233729,62500)
    assert 85*F(4727,100)*F(1057,1024)*2**87*F(9,28)*mass**2/K**2 > F(1,10)
    ko = 158659905395
    assert 1-v-F(730*m,2**61)*(sigma+F(1,2**34))**2 < 0
    surplus = 2*m*(F(h,2**64)-F(25474628,2**48))-F(1,1210)
    assert surplus > 0 and surplus*2**145 > 2*m+17
    assert 3**2500 > 2**3962
    assert 4*k+1 < 6*(ko-2)
    assert 3**20000 > 2**31699
    assert 4*k+1 < 2**41 and 3**15601 < 2**24727
    assert 41+F(24727*ell,15601) < 2**30
    return dict(width=ell,k=k,delta=str(delta),pair_overlap_scale="1669505268747*2^-64",
                H=0,legal_mass_lower="q/2^43",
                Q=Q,R=R,height_log2_discount=b_discount,
                nonperiodic_seed_factor="4727/100",annular_coefficient="1/10",
                log2_addend=158,log2_denominator_ratio_vs_previous="<2^-3961",
                log2_denominator_ratio_vs_391="<2^-31698")


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
