#!/usr/bin/env python3
"""Replay the centered overlap edge and multiplicity rounding on the §346 census."""
from fractions import Fraction as F
import json
from math import factorial, floor
from pathlib import Path

from lau_density_fixed_suffix_mass_transfer import log_interval


def certificate():
    root = Path(__file__).resolve().parents[1]
    seed = json.loads((root / "results/lau-density-fclosing-tier-centered-rank-200950-617165900.json").read_text())["seed"]
    L, k = int(seed["L"]), int(seed["k"])
    assert (L, k, seed["projection"], seed["credit"]) == (617165900, 159155332506, 493732673, 413864615)
    # This field uses +71 in the base loss; the selector gate charges +103.
    delta = F(seed["margin_at_chosen_k_lo"]) - 32
    assert delta == F(6927, 10000)
    m = k-4
    low3, _ = log_interval(F(3), n=20)
    x = delta*F(109861228, 10**8)
    assert low3 > F(109861228, 10**8)
    r = F(3**67, 4900000000*2**74)
    v = 1/(r*sum(x**j/factorial(j) for j in range(15)))
    a = F(135544, 5)
    def reserve(u):
        return 1-v-m*u*u/F(2**95)*(1+3**18*v)
    assert reserve(a) > F(1, 40000)
    assert reserve(27110) < 0
    assert 2*m*((a-27106)/2**47-F(1,2**145)) > F(63, 10000)
    assert 0 < a/2**47 < F(1,16)
    l2, u2 = log_interval(F(2))
    l32, u32 = log_interval(F(3, 2))
    Q = (k-2)*L-k
    low, high = Q*(1+l32/u2), Q*(1+u32/l2)
    f = floor(low)
    R = k-2+f
    assert f == floor(high) == 155683328150968790006
    assert R == 155683328310124122510 and R >= 7
    assert low-f > F(5, 6) and 2**5*50**6 > 89**6
    assert F(113,100)*F(133,50)>3
    return dict(width=L, k=k, delta_lower=str(delta), overlap_coefficient=str(a),
                overlap_scale="2^-47", selector_reserve_lower="1/40000",
                rejected_overlap_coefficient=27110, seed_factor_after_deletion="133/50",
                annular_coefficient=3, denominator_addend=211,
                denominator_log2_saving_in_M=">63/10000")


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
