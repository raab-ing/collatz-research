#!/usr/bin/env python3
"""Directed scalar and clock comparisons for the running even-target cutoff."""
import json
from fractions import Fraction as F

debit = 60000 * 3**206 * 2**48
gap = F(9999, 10000) * F(27, 2) * F(5, 3) - F(112, 5)
if not (9 * 2**387 <= debit < 9 * 2**388 and gap == F(391, 4000)
        and gap * 2**4 > 1 and 2**10 > 1000
        and sum(F(7, 10)**j / d for j, d in enumerate((1, 1, 2, 6))) > 2
        and 243 * 2**18 < 2**26 and 617121126 > 1000):
    raise ArithmeticError("cutoff constants")
eps = F(1, 10**12)
rows = []
for q, C, raw, slope, saving in ((1, '170', '169.81', '3.4881', 0),
                                  (3, '439', '438.95', '10.46', 1)):
    inv_eta = F(108*q, 31)
    sub = 140*(F(C)-F(raw)) - ((inv_eta + F(raw)/1000)*F(7, 10)-saving)
    lin = 1000*(F(slope)-inv_eta-eps) - ((inv_eta + eps)*F(7, 10)-saving)
    if min(sub, lin) <= 0:
        raise ArithmeticError((q, sub, lin))
    rows.append([q, str(sub), str(lin)])
print(json.dumps({"deletion_gap_before_periodic_seed": str(gap),
                  "first_dyadic_debit_pass": 388,
                  "positive_clock_reserves_q_sublinear_linear": rows},
                 indent=2, sort_keys=True))
