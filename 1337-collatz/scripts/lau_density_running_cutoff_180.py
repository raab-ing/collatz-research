#!/usr/bin/env python3
"""Exact log and clock guards for the finer size-dependent even-target cap."""
from fractions import Fraction as F
import json
from lau_density_fixed_suffix_mass_transfer import log_interval

def certificate():
    low, high = F(6931,10000), F(1733,2500)
    eta = F(899,3125)
    l2, u2 = log_interval(F(2), n=60)
    l43, _ = log_interval(F(4,3), n=60)
    assert low < l2 <= u2 < high and l43 > eta and 40*high < 28
    assert 28*170000**2 < 2**40
    assert 180*low > 1
    eps = F(1,10**12)
    rows = [(1,170,F('169.81'),F('3.4881'),0),(3,439,F('438.95'),F('10.46'),1)]
    s, z = [], []
    for q, C, C0, c, saved in rows:
        sub = (C-C0)*180*low-((q/eta+C0/170000)*high-saved)
        lin = 1000*(c-q/eta-eps)-((q/eta+eps)*high-saved)
        assert sub > 0 and lin > 0
        s.append(str(sub))
        z.append(str(lin))
    assert (F(180,280)**2) == F(81,196)
    return dict(clock_divisor=180, old_divisor=280, derivative_upper="1/170000",
                sublinear_reserves=s, linear_reserves=z, onset_exponent_ratio="81/196")

if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
