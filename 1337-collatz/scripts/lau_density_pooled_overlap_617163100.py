#!/usr/bin/env python3
"""Replay the pooled pair-debit estimate on the 617163036 profile."""
import json
from fractions import Fraction as F
from pathlib import Path

from lau_density_exact_overlap_cap_617163100 import certificate as previous
from lau_density_threshold_exact_crossing import certificate as endpoint


def certificate():
    old, tail = previous(), endpoint()
    assert (tail["annular_coefficient"], tail["log2_addend"]) == (2982,160)
    path = Path(__file__).resolve().parents[1] / "results/lau-density-fclosing-centered-fixed-suffix-617163100.json"
    out = json.loads(path.read_text())
    s = out["seed"]
    k, d, J = int(s["k"]), int(out["propagation"]["d0"]), s["projection"]
    raw = F(s["raw_gate"])
    P = raw-J+k+d//2+103
    assert P == F(328421442837100763404805848616012281,2**80)
    cap, delta = F(14543,5000), F(s["tail_charged_gate_floor"])
    assert F(s["actual_top_debit"]) < cap and 3**14543 < 597**2500
    x = delta*F(109861228,10**8)
    r = F(3**67,4900000000*2**74)
    v = 1/(r*(1+x+x*x/2))
    m, A, h = k-5, F(17639,2048), 700000000
    C = F(8771,25)
    assert 1+v*(1+596*P/(cap*m)) < C
    def reserve(a):
        return 1-v-C*m*a*a/2**61-F(26,h)
    assert reserve(A)>F(7,2**25)>reserve(A+F(1,2048))>0
    assert A/2**30 < F(1,16)
    assert 2*m*(A-F(13522,2048))/2**30 > 596+F(2,5)
    assert F(2,5)*2**145 > 2*m
    return dict(width=old["width"], pooled_pair_cap_per_pair=str(C),
                conditional_last_cap=26, pair_overlap_scale="17639*2^-41",
                end_strip_scale="1/700000000", legal_mass_lower="7*q/2^25",
                R=old["R"], annular_coefficient=2982, log2_addend=160,
                effective_denominator_ratio_vs_363="<2^(-596*M)")


if __name__ == "__main__":
    print(json.dumps(certificate(),indent=2))
