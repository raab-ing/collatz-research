#!/usr/bin/env python3
"""Exact transfer of the refined 617121175 Fourier witness to the 384-delay phase and protected depth-nine tree of §413, and the §421 arithmetic cutoff."""
import json
from fractions import Fraction as F
from math import floor
from pathlib import Path

from lau_density_fixed_suffix_mass_transfer import log_interval


def certificate():
    root = Path(__file__).resolve().parents[1]
    cert = json.loads((root / "results/lau-density-fclosing-adaptive-halfsteps-500-wide-617121175.json").read_text())
    s, p = cert["seed"], cert["propagation"]
    ell, k, d = int(s["short_window"]), int(s["k"]), int(p["d0"])
    assert (ell,k,d,s["projection"],s["credit"]) == (617121111,159095110455,225708125940,496011097,417605425)
    assert (p["D0"], p["delta_1"], p["Jc"], p["B_bits"], p["C_acc"], p["C_ord"]) == ("200929500000","24778625940",1431,139,170,439)
    assert F(p["fix_4_5_C_acc_ub"]) < F(16981,100)
    assert F(p["fix_4_5_C_ord_ub"]) < F(43895,100)
    assert F(p["prop_7_1_linear_excess_ub"]) < F(1,10**12)
    assert F(s["actual_top_debit"]) < F(29084,10000)
    P = F(24414821,10**6)
    assert log_interval(P/16)[0]+4*log_interval(F(2))[0] > F(s["actual_top_debit"])*log_interval(F(3),n=60)[1]
    assert F(int(s["low_shell_surplus_units"]), 2**80) > 36
    delta = F(s["tail_charged_gate_floor"])
    assert delta == F(752269779348315706935511, 2**80) > 0
    log3 = F(109861228, 10**8)
    r = F(3**67, 4900000000*2**74)
    assert log_interval(F(3), n=20)[0] > log3 and r > 1
    x = delta*log3
    v = 1/(r*(1+x+x*x/2+x**3/6+x**4/24))
    a, m = k-2, k-5
    h = 2651437225441
    sigma = F(h,2**34)
    reserve = 1-v-F( (1+v*P**2)*m,2**61)*sigma**2
    assert reserve > F(9,2**48)
    l2,u2 = log_interval(F(2))
    l32,u32 = log_interval(F(3,2))
    lo,hi = 1+l32/u2,1+u32/l2
    Q = a*ell-k-206
    f = floor(Q*lo)
    assert f == floor(Q*hi) and Q*lo-f > F(1,10)
    b_discount = floor(k*lo)
    assert b_discount == floor(k*hi) == 252159784119
    R = a-48+f
    assert F(107,100)**10 < 2 and 10 <= R < 2**71
    assert (F(9999,10000)*F(27,2)*F(107,100)-F(72,5))*2**10 > 1
    assert 60000*3**206*2**48 < 9*2**388
    mass = F(286741,10**21)
    assert F(p["Z_final_lo"])-F(p["fix_4_4_T_Jc_ub"]) > mass
    K = F(3665609,10**6)
    assert 85*F(72,5)*F(1057,1024)*2**87*F(9,28)*mass**2/K**2 > F(3845,10**7)
    assert F(3845)*(1+F(2661362,10**9)) > 3855
    ko = 159157580131
    assert 1-v-F( (1+v*P**2)*m,2**61)*(sigma+F(1,2**34))**2 <= F(9,2**48)
    assert (4*k+1)*2**23 < 3*(ko-2)*3**15
    assert 4*k+1 < 2**41 and 3**15601 < 2**24727
    assert 41+F(24727*ell,15601) < 2**30
    return dict(width=ell,k=k,delta=str(delta),pair_overlap_scale="2651437225441*2^-64",
                H=0,legal_mass_lower="9q/2^48",
                Q=Q,R=R,height_log2_discount=b_discount,
                nonperiodic_seed_factor="72/5",annular_coefficient="3845/10000000", uniform_after_siblings="3855/10000000",
                log2_addend=158,log2_denominator_ratio_vs_previous="<2^-23")


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
