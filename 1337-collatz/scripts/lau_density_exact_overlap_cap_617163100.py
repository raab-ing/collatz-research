#!/usr/bin/env python3
"""Exact transfer of the per-factor cap to the overlap census."""
import json
from fractions import Fraction as F
from pathlib import Path

from lau_density_fixed_suffix_mass_transfer import log_interval
from lau_density_retuned_overlap_617163100 import certificate as previous
from lau_density_reverse_crossing_window import certificate as endpoint


def certificate():
    old, tail = previous(), endpoint()
    assert (tail["annular_coefficient"], tail["log2_addend"]) == (314,160)
    assert old["R"] == 155816294806794960842
    p = Path(__file__).resolve().parents[1] / "results/lau-density-fclosing-centered-fixed-suffix-617163100.json"
    data = json.loads(p.read_text())["seed"]
    cap, delta = map(F, (data["actual_top_debit"], data["tail_charged_gate_floor"]))
    assert cap < F(14543,5000) and 3**14543 < min(597**2500,25**5000)
    assert log_interval(F(3),n=20)[0] > F(109861228,10**8)
    x = delta*F(109861228,10**8)
    r = F(3**67,4900000000*2**74)
    v = 1/(r*(1+x+x*x/2))
    assert 0 < v < F(596,597)
    A, h, m = F(13522,2048), 700000000, int(data["k"])-5
    cost = lambda a: F(597*m,2**61)*a*a
    assert 1-v-cost(A)-F(26,h) > F(7,2**25)
    assert 1-v-cost(A+F(1,2048))-F(26,h) < 0
    assert A/2**30 < F(1,16)
    assert 2*m*(A-F(12229,2048))/2**30 > 187+F(3,10)
    assert F(3,10)*2**145 > 2*m
    mass = F(947473,10**18)
    assert 85*7*F(53,25)*F(1057,1024)*2**87*F(9,28)*F(50,257)**2*mass**2 > 2200
    return dict(width=old["width"], conditional_pair_cap=597,
                conditional_last_cap=26, pair_overlap_scale="13522*2^-41",
                end_strip_scale="1/700000000", legal_mass_lower="7*q/2^25",
                R=old["R"], annular_coefficient=2200, log2_addend=160,
                effective_denominator_ratio_vs_361="<2^(-187*M)")


if __name__ == "__main__":
    print(json.dumps(certificate(),indent=2))
