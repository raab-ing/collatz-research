#!/usr/bin/env python3
"""Exact log comparison for the width 617121186 pair overlap."""
import json
from fractions import Fraction as F
from pathlib import Path
from lau_density_fixed_suffix_mass_transfer import log_interval


def certificate():
    root = Path(__file__).resolve().parents[1] / "results"
    src = json.loads((root / "lau-density-fclosing-adaptive-halfsteps-617121250.json").read_text())
    census = json.loads((root / "lau-density-fclosing-skew-census-617121250.json").read_text())
    s = src["seed"]
    k, ell = int(s["k"]), s["short_window"]
    assert (k, ell) == (159282923118, 617121186)
    c = F(s["actual_top_debit"])
    assert c == F(1758012432312889243814315,2**79)
    assert F(int(s["low_shell_surplus_units"]),2**80) > 36
    P = F(24414821,10**6)
    logP_lo = log_interval(P/16)[0]+4*log_interval(F(2))[0]
    assert logP_lo > c*log_interval(F(3),n=60)[1]
    delta = F(s["tail_charged_gate_floor"])
    assert delta == F(104428505405499527133,2**80)
    x = delta*F(109861228,10**8)
    v = 1/(F(3**67,4900000000*2**74)*(1+x+x*x/2+x**3/6+x**4/24))
    m = k-5
    h0, h1 = 111175005638, 111178092336
    assert census["pair_overlap_scale"] == f"{h0}*2^-64"
    assert census["H"] == 0 and census["legal_mass_lower"] == "3q/2^50"
    price = 1+v*P**2
    def reserve(h):
        return 1-v-price*m*F(h*h,2**129)
    assert reserve(h1) > F(3,2**50) > reserve(h1+1)
    assert 16*h1 < 2**64
    slack = 38*m*(h1-h0)-2**64
    assert slack == 236270574158381596
    assert slack*2**145 > 38*m*2**64
    K = F(3665609,10**6)
    mass = F(1226849,10**21)
    assert 85*F(7163,100)*F(1057,1024)*2**87*F(9,28)*mass**2/K**2 > F(350165,10**7)
    assert 350165*(1+F(2661362,10**9)) > 351096
    return dict(width=ell,k=k,power_upper=str(P),overlap_lattice_bits=64,
                old_overlap_numerator=h0,new_overlap_numerator=h1,next_numerator_misses=True,
                legal_mass_lower="3q/2^50",log2_gain_lower="M/19",floor_slope_slack=slack,
                base_annular_coefficient="350165/10000000",
                uniform_after_short_tree="351096/10000000")


if __name__ == "__main__":
    print(json.dumps(certificate(),indent=2))
