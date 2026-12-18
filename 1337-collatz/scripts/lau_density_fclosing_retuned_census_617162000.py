#!/usr/bin/env python3
"""Exact transfer of the refined 617162000 Fourier witness to the retuned overshoot-aware census."""
import json
from fractions import Fraction as F
from math import floor
from pathlib import Path

from lau_density_fixed_suffix_mass_transfer import log_interval


def certificate():
    root = Path(__file__).resolve().parents[1]
    cert = json.loads((root / "results/lau-density-fclosing-retuned-period-617162000.json").read_text())
    s, p = cert["seed"], cert["propagation"]
    ell, k, d = int(s["short_window"]), int(s["k"]), int(p["d0"])
    assert (ell,k,d,s["projection"],s["credit"]) == (617161936,158579463765,225730030680,496043910,417357960)
    assert (p["D0"], p["delta_1"], p["Jc"], p["B_bits"], p["C_acc"], p["C_ord"]) == ("200949000000","24781030680",1431,139,170,439)
    assert F(s["actual_top_debit"]) < 3
    assert F(int(s["low_shell_surplus_units"]), 2**80) > 36
    delta = F(s["tail_charged_gate_floor"])
    assert delta == F(2210622870832048074711, 2**80) > 0
    log3 = F(109861228, 10**8)
    r = F(3**67, 4900000000*2**74)
    assert log_interval(F(3), n=20)[0] > log3 and r > 1
    x = delta*log3
    v = 1/(r*(1+x+x*x/2))
    a, m = k-2, k-5
    reserve = 1-v-F(730*m*36,2**61)
    assert reserve > F(1,1024)
    l2,u2 = log_interval(F(2))
    l32,u32 = log_interval(F(3,2))
    lo,hi = 1+l32/u2,1+u32/l2
    Q = a*ell-k-206
    f = floor(Q*lo)
    assert f == floor(Q*hi) and Q*lo-f > F(3,5)
    b_discount = floor(k*lo)
    assert b_discount == floor(k*hi) == 251342503451
    R = a-14+f
    assert F(151,100)**5 < 8 and 10 <= R < 2**71
    assert F(1,25)*2**10 > 1
    mass = F(689483,10**18)
    assert F(p["Z_final_lo"])-F(p["fix_4_4_T_Jc_ub"]) > mass
    K = F(53,100)*8*F(125992105,10**8)*F(77,80)*F(9678581,12500000)*F(931703,1000000)+F(931703,1000000)**-3
    assert 85*F(181,5)*F(1057,1024)*2**87*F(9,28)*mass**2/K**2 > 3070
    ko = 159295245521
    assert 4*k+1 < 6*(ko-2)
    assert 3**931 > 2**1475
    assert 4*k+1 < 2**41 and 3**15601 < 2**24727
    assert 41+F(24727*ell,15601) < 2**30
    return dict(width=ell,k=k,delta=str(delta),pair_overlap_scale="6*2^-30",
                H=0,legal_mass_lower="q/1024",
                Q=Q,R=R,height_log2_discount=b_discount,
                nonperiodic_seed_factor="181/5",annular_coefficient=3070,
                log2_addend=158,log2_denominator_ratio_vs_380="<2^-1474")


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
