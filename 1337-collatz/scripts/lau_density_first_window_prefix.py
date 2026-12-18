#!/usr/bin/env python3
"""Directed rounding and clock reserves for the first-window prefix debit."""
import json
from fractions import Fraction as F

A = 803718200004
k = 159151879973
reserve_ratio_upper = F(60000 * 2**64, 17 * 3**294)
rounding_slack = (F(9999, 10000) * F(51, 2) * F(28, 25)
                  - F(571, 20)) * 2**8 - 1
if not (reserve_ratio_upper < 1 and rounding_slack > 0
        and A < 2**72 and k - 4 > 2**37
        and 2**71 + 2**92 + 15 < 2**145 and 617121136 > 2**29 and 25 < 32):
    raise ArithmeticError("first-window guard")
rows = []
for q, C, raw, slope in [(1, '170', '169.81', '3.4881'),
                         (3, '439', '438.95', '10.46')]:
    eps = F(1, 10**12)
    sub = (F(C) - F(raw)) * 5 * 2**30 - 2**19 * (4*q + F(raw))
    lin = (F(slope) - F(108*q, 31) - eps) * 2**36 - 2**19 * (4*q + eps)
    if min(sub, lin) <= 0:
        raise ArithmeticError((q, sub, lin))
    rows.append([q, str(sub), str(lin)])
print(json.dumps({"first_window": A, "seed_depth": k,
                  "debit_comparison_passes": reserve_ratio_upper < 1,
                  "periodic_deletion_slack_at_R8": str(rounding_slack),
                  "clock_slacks_q_sublinear_linear": rows},
                 sort_keys=True, indent=2))
