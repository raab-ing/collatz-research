#!/usr/bin/env python3
"""Exact seed and terminal mass rounding on the §425 matched census."""
from fractions import Fraction as F
from math import floor
from pathlib import Path
import json
from lau_density_fixed_suffix_mass_transfer import log_interval

def certificate():
    path = Path(__file__).resolve().parents[1] / "results/lau-density-fclosing-adaptive-halfsteps-500-wide-617121175.json"
    cert = json.loads(path.read_text())
    s, p = cert["seed"], cert["propagation"]
    ell, k = s["short_window"], int(s["k"])
    assert (ell, k) == (617121111, 159095110455)
    Q = (k-2)*ell-k-206
    assert Q == 98180951158327962622
    l2,u2 = log_interval(F(2))
    l32,u32 = log_interval(F(3,2))
    lo,hi = 1+l32/u2,1+u32/l2
    f = floor(Q*lo)
    assert f == floor(Q*hi) == 155613125871085183286
    assert Q*lo-f > F(43,400) and F(10773,10000)**400 < 2**43
    R = k-2-48+f
    assert R == 155613126030180293691 and R >= 13
    g = F(334,335)*F(27,2)*F(10773,10000)-F(29,2)
    assert g*2**13 > 1
    Z, T = F(p["Z_final_lo"]), F(p["fix_4_4_T_Jc_ub"])
    mass = F(2867419999,10**25)
    assert Z-T > mass
    K = F(3665609,10**6)
    value = 85*F(29,2)*F(1057,1024)*2**87*F(9,28)*mass**2/K**2
    beta = F(387209,10**9)
    assert value > beta and beta*(1+F(2661362,10**9)) > F(388239,10**9)
    assert beta > F(3845,10**7) and F(388239,10**9) > F(3855,10**7)
    return dict(Q=Q, R=R, log_remainder=">43/400", logarithm_multiplier=">10773/10000",
                pre_deletion_coefficient_gap=str(g), nonperiodic_seed_factor="29/2",
                net_terminal_mass=str(mass), base_coefficient=str(beta),
                uniform_coefficient="388239/1000000000")

if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
