#!/usr/bin/env python3
"""Directed same-seed overlap trade for the first-hit count at width 617124936."""
import json
from fractions import Fraction as F
from pathlib import Path

from lau_density_fixed_suffix_mass_transfer import log_interval


def certificate():
    src = Path(__file__).resolve().parents[1] / "results"
    seed = json.loads((src / "lau-density-fclosing-skew-period-617125000.json").read_text())["seed"]
    census = json.loads((src / "lau-density-fclosing-skew-census-617125000.json").read_text())
    ell, k, m = 617124936, 158659905395, 158659905390
    assert (int(seed["short_window"]), int(seed["k"])) == (ell, k)
    assert F(seed["actual_top_debit"]) < 3
    assert int(seed["low_shell_surplus_units"]) > 36*2**80
    delta = F(seed["tail_charged_gate_floor"])
    assert delta == F(1579299966865381905677, 2**80)
    assert log_interval(F(3), n=20)[0] > F(109861228,10**8)
    x = delta*F(109861228,10**8)
    rho = F(3**67,4900000000*2**74)
    assert rho > 1
    v = 1/(rho*(1+x+x*x/2))
    h = 134122592130
    reserve = lambda j: 1-v-F(730*m*j*j,2**129)
    assert reserve(h) > F(1,2**45) and reserve(h+1) < 0
    old_overlap = F(2046548,2**48)
    new_overlap = F(h,2**64)
    assert old_overlap < new_overlap < F(1,16)
    R0 = census["R"]
    assert R0 == 155188407819754475006
    R = R0-15
    assert 10 <= R < 2**71
    assert F(39,25)**20 < 2**13
    assert (24*F(39,25)-F(374,10))*2**10 > 1
    surplus = 2*m*(new_overlap-old_overlap)-F(1,2600)
    assert surplus > 0 and surplus*2**145 > 2*m+15
    K = F(96523,25000)
    mass = F(107960,10**19)
    assert 85*F(374,10)*F(1057,1024)*2**87*F(9,28)*mass**2/K**2 > F(319,250)
    return dict(width=ell, k=k, h=h, denominator_bits=64, legal_mass_lower="q/2^45",
                next_index_reserve="negative lower bound", R=R, same_annular_coefficient="319/250",
                log2_denominator_saving=">M/2600")


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
