#!/usr/bin/env python3
"""Exact selector-pair price and floor-safe height gain at physical width 617121811."""
from fractions import Fraction as F
import json
from pathlib import Path


def certificate():
    base = Path(__file__).resolve().parents[1] / "results"
    name = "lau-density-fclosing-adaptive-skew-period-617121875.json"
    seed = json.loads((base / name).read_text())["seed"]
    census = json.loads((base / "lau-density-fclosing-skew-census-617121875.json").read_text())
    ell, k = int(seed["short_window"]), int(seed["k"])
    assert (ell, k) == (617121811, 158902582196)
    assert F(int(seed["low_shell_surplus_units"]), 2**80) > 36
    c = F(seed["actual_top_debit"])
    P = F(48831, 2000)
    assert c == F(3516028454727715911565920, 2**80) < F(29084, 10000)
    assert 3**29084 * 2000**10000 < 48831**10000
    delta = F(seed["tail_charged_gate_floor"])
    assert delta == F(1519697352510373870661, 2**80)
    x = delta * F(109861228, 10**8)
    v = 1 / (F(3**67, 4900000000 * 2**74) * (1+x+x*x/2))
    price = 1+v*P**2
    assert price < 596

    m = k-5
    h0, h1 = 132832910945, 147092481761
    assert census["pair_overlap_scale"] == f"{h0}*2^-64"
    assert census["H"] == 0 and census["legal_mass_lower"] == "q/2^47"
    reserve = lambda h: 1-v-price*m*F(h*h, 2**129)
    assert reserve(h1) > F(1, 2**47) > reserve(h1+1)
    assert 16*h1 < 2**64
    slack = 2*m*(h1-h0)-245*2**64
    assert slack == 12312949136809729792
    assert slack * 2**145 > 2*m * 2**64

    R = census["R"]
    assert 10 <= R < 2**71
    assert census["annular_coefficient"] == "7149/1000000"
    K = F(370203, 100000)
    mass = F(858108, 10**21)
    coefficient = F(72569, 10**7)
    assert 85*F(619,20)*F(1057,1024)*2**87*F(9,28)*mass**2/K**2 > coefficient
    return dict(width=ell, k=k, cap_upper="29084/10000", power_upper=str(P),
                fixed_pair_price_upper=596, old_overlap_numerator=h0,
                new_overlap_numerator=h1, overlap_lattice_bits=64,
                legal_mass_lower="q/2^47", next_numerator_misses=True,
                exponent_gain_lower="245M", floor_slope_slack=slack, R=R,
                annular_coefficient="72569/10000000")


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
