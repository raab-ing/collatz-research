#!/usr/bin/env python3
"""Exact gain from the fourth-order exponential lower bound on a fixed seed."""
from fractions import Fraction as F
import json
from pathlib import Path


def certificate():
    root = Path(__file__).resolve().parents[1] / "results"
    census = json.loads((root / "lau-density-fclosing-skew-census-617121500.json").read_text())
    ell, k = census["width"], census["k"]
    assert (ell, k) == (617121436, 159000778313)
    m = k-5
    delta = F(census["delta"])
    assert delta == F(1924336154427733955551, 2**80)
    x = delta*F(109861228, 10**8)
    r = F(3**67, 4900000000*2**74)
    v = 1/(r*(1+x+x*x/2+x**3/6+x**4/24))
    price = 1+v*F(48831,2000)**2
    h0,h1 = 155779035047,155779055596
    assert census["pair_overlap_scale"] == f"{h0}*2^-64"
    assert census["H"] == 0 and census["legal_mass_lower"] == "q/2^45"
    assert 16*h1 < 2**64
    def reserve(h):
        return 1-v-price*m*F(h*h,2**129)
    assert reserve(h1) > F(1,2**45) > reserve(h1+1)
    slack = 6000*m*(h1-h0)-2**64
    assert slack > 0 and slack*2**145 > 6000*m*2**64
    assert 85*F(5279,50)*F(1057,1024)*2**87*F(9,28)*F(1226849,10**21)**2 / F(36718379,10**7)**2 > F(514381,10**7)
    return dict(width=ell,k=k,old_overlap_numerator=h0,new_overlap_numerator=h1,
                overlap_lattice_bits=64,legal_mass_lower="q/2^45",
                next_numerator_misses=True,log2_gain_lower="M/3000",
                floor_slope_slack=slack,annular_coefficient="514381/10000000")


if __name__ == "__main__":
    print(json.dumps(certificate(),indent=2))
