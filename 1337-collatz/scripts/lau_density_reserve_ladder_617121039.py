#!/usr/bin/env python3
"""Replay the indexed reserve ladder using the exact §514 receipt."""
from fractions import Fraction as F
import json
from math import factorial
from pathlib import Path

p = Path(__file__).resolve().parents[1] / "results/lau-density-reprice-617121039.json"
row = json.loads(p.read_text())
H, S = (row["unfiltered"][key] for key in ("H", "scale"))
B, k = row["weighted_sum"], row["k"]
r0 = F(3**67, 4900000000*2**74)
delta = F(40693114797717903359, 2**79)
assert sum(F(11,10)**j/factorial(j) for j in range(6)) > 3
a, a_old = F(7,4096), F(1,512)
assert (1-delta*F(11,10))/r0 > 1-a
def theta(rho, upper):
    return (F(1,2**144)-F(1,2**rho))/(2*upper+F(1,2**144))

g = F(2*H*B,S*2**232)
fee = 4*(k-5)+24
assert (g*(theta(200,a)-theta(176,a_old))-F(1,2**126))*2**240 > fee
assert (g*F(1,2**200)/(2*a+F(1,2**144))-F(1,2**179))*2**240 > 4*(k-5)+1
assert F(H,S)*(1+theta(200,a)) < 2**113
xi = F(3,2)*F(13370,10000)*r0**2
K_lo = F(24952674,10**9)/F(10301707,10000)
assert K_lo*(xi-F(1,2**32)) > F(51,2**20)
assert 155807078944530426356 > 2**30+214
print(json.dumps(dict(a="7/4096", rho_min=145, rho_max=200,
                      uniform_log_gain_over_M_gt="2^-126",
                      adjacent_log_gain_over_M_gt="2^-179"), indent=2))
