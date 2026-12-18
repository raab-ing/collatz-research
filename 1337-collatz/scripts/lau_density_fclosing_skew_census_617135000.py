#!/usr/bin/env python3
"""Exact transfer of the refined 617135000 Fourier witness to the finite ladder census of §386."""
import json
from fractions import Fraction as F
from math import floor
from pathlib import Path

from lau_density_fixed_suffix_mass_transfer import log_interval


def certificate():
    root = Path(__file__).resolve().parents[1]
    cert = json.loads((root / "results/lau-density-fclosing-skew-period-617135000.json").read_text())
    s, p = cert["seed"], cert["propagation"]
    ell, k, d = int(s["short_window"]), int(s["k"]), int(p["d0"])
    assert (ell,k,d,s["projection"],s["credit"]) == (617134936,158116675020,225714304200,496022209,417247519)
    assert (p["D0"], p["delta_1"], p["Jc"], p["B_bits"], p["C_acc"], p["C_ord"]) == ("200935000000","24779304200",1431,139,170,439)
    assert F(s["actual_top_debit"]) < 3
    assert F(int(s["low_shell_surplus_units"]), 2**80) > 36
    delta = F(s["tail_charged_gate_floor"])
    assert delta == F(3814700769741449242573, 2**80) > 0
    log3 = F(109861228, 10**8)
    r = F(3**67, 4900000000*2**74)
    assert log_interval(F(3), n=20)[0] > log3 and r > 1
    x = delta*log3
    v = 1/(r*(1+x+x*x/2))
    a, m = k-2, k-5
    reserve = 1-v-F(730*m*81,2**61)
    assert reserve > F(1,1024)
    l2,u2 = log_interval(F(2))
    l32,u32 = log_interval(F(3,2))
    lo,hi = 1+l32/u2,1+u32/l2
    Q = a*ell-k-206
    f = floor(Q*lo)
    assert f == floor(Q*hi) and Q*lo-f > F(9,50)
    b_discount = floor(k*lo)
    assert b_discount == floor(k*hi) == 250609000645
    R = a-14+f
    assert F(113,100)**50 < 2**9 and 10 <= R < 2**71
    assert F(1,50)*2**10 > 1
    mass = F(319179,10**18)
    assert F(p["Z_final_lo"])-F(p["fix_4_4_T_Jc_ub"]) > mass
    K = F(2110281,500000)
    assert 85*F(271,10)*F(1057,1024)*2**87*F(9,28)*mass**2/K**2 > 676
    ko = 158827892811
    assert 4*k+1 < 6*(ko-2)
    assert 3**10000 > 2**15849
    assert 4*k+1 < 2**41 and 3**15601 < 2**24727
    assert 41+F(24727*ell,15601) < 2**30
    return dict(width=ell,k=k,delta=str(delta),pair_overlap_scale="9*2^-30",
                H=0,legal_mass_lower="q/1024",
                Q=Q,R=R,height_log2_discount=b_discount,
                nonperiodic_seed_factor="271/10",annular_coefficient=676,
                log2_addend=158,log2_denominator_ratio_vs_previous="<2^-15848")


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
