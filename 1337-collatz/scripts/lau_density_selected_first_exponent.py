#!/usr/bin/env python3
"""First-coordinate arithmetic/projection check and exact §422 debit."""
import json
from fractions import Fraction

F = Fraction
ratio = F(3**67, 4900000000 * 2**74)
P = F(24414821, 10**6)
x = F(752269779348315706935511, 2**80) * F(109861228, 10**8)
v = 1/(ratio * sum(x**j / d for j, d in enumerate((1, 1, 2, 6, 24))))
price = F(27, 2)
debit_gap = F(9, 335 * 2**48) - price * (F(1, 2**57) + F(6, 2**145))
rounding = F(334, 335) * F(27, 2) * F(107, 100) - F(72, 5)
if not (ratio > 1 and 1+v*P < price and debit_gap > 0 and rounding*2**10 > 1
        and 3**15 < 2**24 and 3**25 < 2**40):
    raise ArithmeticError("directed bound failed")

# Illustrate the exact projected-to-full acceptance ratio after freezing e1.
# Remaining windows are complete periods; fix the suffix as in the proof.
k, small_w = 5, 54
mod = 3**k
xs = [3*pow(2, -e, mod) for e in range(81, 81+small_w)]
ys = [9*pow(2, -e, mod) for e in range(140, 140+small_w)]
records = {}
for s in (1, 2, 4, 5, 7, 8):
    row = []
    for e1 in range(14, 20):
        phase = s-pow(2, -e1, mod)-27*pow(2, -200, mod)-81*pow(2, -204, mod)
        hits = [sum((phase-x-y) % 3**j == 0 for x in xs for y in ys) for j in (3, k)]
        legal = (pow(2, e1, 9)*s) % 9 in (4, 7)
        expected = [small_w**2//(2*3**(j-2)) if legal else 0 for j in (3, k)]
        if hits != expected:
            raise ArithmeticError((s, e1, hits, expected))
        row.append(hits)
    records[s] = row
print(json.dumps({"debited_probability_gap_over_q": str(debit_gap),
                  "rounding_gap_before_periodic_deletion": str(rounding),
                  "selector_price_upper": str(price),
                  "miniature_acceptance_counts_J3_k5": records},
                 indent=2, sort_keys=True))
