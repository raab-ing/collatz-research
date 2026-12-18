#!/usr/bin/env python3
"""Advance the strict §535 overlap root to reserve 1600 by scalar arithmetic."""
import hashlib
import json
from fractions import Fraction as F
from math import factorial, isqrt
from pathlib import Path

def replay():
    path = Path(__file__).resolve().parents[1] / "results/lau-density-uniform-dominates-lifts-617121036.json"
    raw = path.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == "bcb3519ba3cd40558fd7265c0d26c02c9baf11023f235c044e1c296675c06a5f"
    old = json.loads(raw)
    S, H, B = old["scale"], old["H800"], old["weighted_sum"]
    assert S == 2**960 and old["rho"] == 800
    d = F(2007994806381607699, 2**77)
    ell = 2*sum(F(1,2**(2*j+1)*(2*j+1)) for j in range(180))
    r0 = F(3**67,4900000000*2**74)
    Q = 2**320
    z = Q/(r0*sum((d*ell)**j/factorial(j) for j in range(25)))
    V = -(-z.numerator//z.denominator)
    assert 0 < V < Q-1
    p = (Q-V)*2**1600-Q
    q = ((Q-V)*2**800-Q)*2**800
    assert p > q > 0
    H1 = isqrt(H*H*p//q)
    assert H1*H1*q <= H*H*p < (H1+1)**2*q
    assert H < H1 < 2**1088
    k, R = 159292666047, 155806322790954082782
    gain = F(2*(H1-H)*B,2**324*S)
    assert (gain-F(1,2**779))*2**1200 > 4*(k-5)+800
    assert R > 1600
    return dict(rho=1600, multiplier_numerator_2_to_320=V,
                starting_reserve=800, increment=H1-H,
                beta="90*2^-1573", log_gain_power=779)

if __name__ == "__main__":
    print(json.dumps(replay(),indent=2))
