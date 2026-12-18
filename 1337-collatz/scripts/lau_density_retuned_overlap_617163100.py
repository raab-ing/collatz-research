#!/usr/bin/env python3
"""Exact reserve retuning on the fixed 617163036 suffix."""
import json
from fractions import Fraction as F
from pathlib import Path

from lau_density_fclosing_centered_fixed_census_617163100 import certificate as seed_census
from lau_density_fixed_suffix_mass_transfer import log_interval
from lau_density_local_tilted_crossing import certificate as local_census


def certificate():
    old, endpoint = seed_census(), local_census()
    assert (old["width"], old["k"], old["R"]) == (617163036,159292003588,155816294806794960855)
    assert (endpoint["annular_coefficient"], endpoint["log2_addend"]) == (712,162)
    p = Path(__file__).resolve().parents[1] / "results/lau-density-fclosing-centered-fixed-suffix-617163100.json"
    data = json.loads(p.read_text())["seed"]
    delta = F(data["tail_charged_gate_floor"])
    assert delta == F(23223560786337389385,2**77) > 0
    lam = F(109861228,10**8)
    assert log_interval(F(3),n=20)[0] > lam
    x = delta*lam
    r = F(3**67,4900000000*2**74)
    v = 1/(r*(1+x+x*x/2))
    a, h, m = F(12229,2048), 700000000, old["k"]-5
    loss = lambda z: 730*m*z*z/2**61
    margin = 1-v-loss(a)-F(28,h)
    assert margin > F(1,2**25)
    assert 1-v-loss(a+F(1,2048)) < 0
    R = old["R"]-13
    assert R == 155816294806794960842 and 10 <= R < 2**71
    assert a/2**30 < F(1,16) and F(1,h)<F(1,8)
    assert (2*m*(a-5)/2**30-F(2,100000)-288)>F(1,10)
    assert F(2**145,10)>2*m+19
    return dict(width=old["width"], pair_overlap_scale="12229*2^-41",
                end_strip_scale="1/700000000", legal_mass_lower="q/2^25",
                next_pair_scale="12230*2^-41 fails without terminal charge",
                height_log2_discount=old["height_log2_discount"], R=R,
                annular_coefficient=712, log2_addend=162,
                effective_denominator_ratio_vs_359="<2^(-288*M)")


if __name__ == "__main__":
    print(json.dumps(certificate(),indent=2))
