#!/usr/bin/env python3
"""Check the first-factor obstruction and reserve trade at §514's exact row."""
from fractions import Fraction as F
import json
from pathlib import Path

p = Path(__file__).resolve().parents[1] / "results" / "lau-density-reprice-617121039.json"
base = json.loads(p.read_text())
H, S = (base["unfiltered"][key] for key in ("H", "scale"))
B, k = base["weighted_sum"], base["k"]
r0 = F(3**67, 4900000000*2**74)
d = F(40693114797717903359, 2**79)
assert 1 < r0 < F(100164, 100000) and d*F(11,10) < F(1,13000)
assert (1-F(1,13000))/F(100164,100000) > 1-F(1,512)
P = 2**144
x = -(-11*P//320)
term = total = P
for j in range(1,66):
    term = -(-term*x//(j*P))
    total += term if j<=64 else 2*term
assert F(total,P) < F(26,25)
minimum_price = F(base["first_price_upper_1e9"]-1,10**9)
assert minimum_price > 1+F(26,25)
assert 4*F(1,32)-d > F(1,9)
assert r0 < 1+F(1,9)
theta = (F(1,2**144)-F(1,2**176))/(F(1,256)+F(1,2**144))
g = 2*F(H*B,S*2**232)*theta
assert (g-F(1,2**123))*2**240 > 4*(k-5)+32
xi = F(3,2)*F(13370,10000)*r0*r0
K_lo = F(24952674,10**9)/F(10301707,10000)
assert K_lo*(xi-F(1,2**32))*2**16 > F(51,16)
print(json.dumps(dict(first_factor_gt="1/32", four_factor_penalty_gt="1/8",
                      new_reserve="2^-176",beta="51*2^-148",
                      log_gain_over_M_gt="2^-123"),indent=2))
