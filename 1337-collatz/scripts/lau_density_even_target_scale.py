#!/usr/bin/env python3
"""Exact finite mod-9 table and clock reserves for the even-target transfer."""
import json
from fractions import Fraction as F

D0 = 200929550000
A = 4 * D0 + 4
C = []
for residue in (1, 2, 4, 5, 7, 8):
    bad = next(d for d in range(1, 7)
               if residue * pow(2, -d, 9) % 9 in (4, 7))
    C.append([residue, bad - 1, bad])

rmax = A + max(row[1] for row in C)
u_lower = ((1 << 145) - rmax - 15) // 2
u = 1 << 140
f = 1 << 70
eps = F(1, 10**12)
rows = []
for q, budget, raw, slope in ((1, '170', '169.81', '3.4881'),
                              (3, '439', '438.95', '10.46')):
    sub = (F(budget) - F(raw)) * f - (4 * q + F(raw)) * rmax
    lin = (F(slope) - F(108 * q, 31) - eps) * u - (4 * q + eps) * rmax
    if not (u_lower > u and sub > 0 and lin > 0):
        raise ArithmeticError((q, u_lower, sub, lin))
    rows.append({"q": q, "sublinear_slack_lower": str(sub),
                 "linear_slack_lower": str(lin)})

print(json.dumps({"A": A, "r_max": rmax, "residue_9_cap_first_excluded": C,
                  "u_lower": u_lower, "directed_clock_reserves": rows},
                 indent=2, sort_keys=True))
