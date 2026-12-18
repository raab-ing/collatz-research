#!/usr/bin/env python3
"""Directed chord debit on the §422 top assignment and §424 reserve."""
import json
from fractions import Fraction as F
from math import factorial, isqrt
from pathlib import Path

def scalar(seed):
    k, d = int(seed["k"]), 225708125940
    J = seed["projection"]
    h_old = 2653327500773
    m = k-5
    c = F(seed["actual_top_debit"])
    p_top = F(seed["raw_gate"])+k+d//2+103-J
    delta = F(seed["tail_charged_gate_floor"])
    x = delta*F(1098612288668, 10**12)
    r0 = F(3**67, 4900000000*2**74)
    v = 1/(r0*sum(x**j/factorial(j) for j in range(13)))
    P = F(244148111, 10**7)
    pair_price = m*(1+v) + v*(P**2-1)*p_top/c
    rhs = (1-v-F(9, 2**48))*2**129/pair_price
    h = isqrt(rhs.numerator//rhs.denominator)
    if h*h == rhs:
        h -= 1
    if not (h*h < rhs <= (h+1)**2 and h < 2**60 and h > h_old and 0 < c < 3):
        raise ArithmeticError("directed overlap condition")
    saving = F(2*m*(h-h_old), 2**64)
    margin = saving-13800
    if not (margin*2**145 > 2*m):
        raise ArithmeticError("floor losses")
    out = {"overlap_numerator": h, "old_numerator": h_old,
           "total_factor_saving": str(p_top),
           "uniform_log2_denominator_saving_over_M_gt": 13800}
    return out


if __name__ == "__main__":
    root = Path(__file__).resolve().parent.parent
    seed = json.loads((root/"results/lau-density-fclosing-adaptive-halfsteps-500-wide-617121175.json").read_text())["seed"]
    print(json.dumps(scalar(seed), sort_keys=True, indent=2))
