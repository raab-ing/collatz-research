#!/usr/bin/env python3
"""Exact transfer of the refined 617163000 Fourier witness to the §367 census."""
import json
from fractions import Fraction as F
from math import floor
from pathlib import Path

from lau_density_fixed_suffix_mass_transfer import log_interval
from lau_density_overshoot_record import certificate as endpoint


def certificate():
    tail = endpoint()
    assert (tail["annular_coefficient"], tail["log2_addend"]) == (3877, 160)
    root = Path(__file__).resolve().parents[1]
    cert = json.loads((root / "results/lau-density-fclosing-inner-grid-617163000.json").read_text())
    s, p = cert["seed"], cert["propagation"]
    ell, k, d = int(s["short_window"]), int(s["k"]), int(p["d0"])
    assert (ell,k,d,s["projection"],s["credit"]) == (617162936,159179614225,225731154000,495273260,417698936)
    assert (p["D0"], p["delta_1"], p["Jc"], p["B_bits"], p["C_acc"], p["C_ord"]) == ("200950000000","24781154000",1431,139,170,439)
    assert F(s["actual_top_debit"]) < 3
    assert F(int(s["low_shell_surplus_units"]), 2**80) > 36
    delta = F(s["tail_charged_gate_floor"])
    assert delta == F(34344076351329934042809, 2**75) > 0
    log3 = F(109861228, 10**8)
    r = F(3**67, 4900000000*2**74)
    assert log_interval(F(3), n=20)[0] > log3 and r > 1
    x = delta*log3
    v = 1/(r*(1+x+x*x/2))
    a, m, h = k-2, k-5, 3000
    reserve = 1-v-F(730*m*36,2**53)-F(28,h)
    assert reserve > F(1,8)
    l2,u2 = log_interval(F(2))
    l32,u32 = log_interval(F(3,2))
    lo,hi = 1+l32/u2,1+u32/l2
    Q = a*ell-k-206
    f = floor(Q*lo)
    assert f == floor(Q*hi) and Q*lo-f > F(1,4)
    b_discount = floor(k*lo)
    assert b_discount == floor(k*hi) == 252293719425
    R = a-7+f
    assert F(713,600)**4 < 2 and 10 <= R < 2**71
    assert F(1,50)*2**10 > 1
    mass = F(947473,10**18)
    assert F(p["Z_final_lo"])-F(p["fix_4_4_T_Jc_ub"]) > mass
    assert 85*F(57,2)*F(1057,1024)*2**87*F(9,28)*F(125,484)**2*mass**2 > 7445
    ko = 159108741859
    assert 4*k+1 < 6*(ko-2)
    assert 3**53 > 2**84 and 3**46 > 2**72
    assert 4*k+1 < 2**41 and 3**15601 < 2**24727
    assert 41+F(24727*ell,15601) < 2**30
    return dict(width=ell,k=k,delta=str(delta),pair_overlap_scale="6*2^-26",
                end_strip_scale="1/3000",legal_mass_lower="q/8",
                Q=Q,R=R,height_log2_discount=b_discount,
                nonperiodic_seed_factor="57/2",annular_coefficient=7445,
                log2_addend=160,log2_denominator_ratio_vs_617163099="<2^-155")


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
