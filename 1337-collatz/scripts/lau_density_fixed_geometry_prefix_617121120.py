#!/usr/bin/env python3
"""Compare §451 cutoff rows and price a fixed-height prefix exactly."""
import json
from fractions import Fraction as F
from pathlib import Path

A, K = 803718000004, 159134653799
M_LO = 2**145
ROOT = Path(__file__).resolve().parents[1] / "results"


def certificate(receipt):
    raw, *filtered = receipt["rows"]
    H0, s0 = raw[2], F(raw[3])
    B, m = receipt["B"], K-5
    dom = {}
    for w, _, h, _, _, beta, _ in filtered:
        nominal = 2*F((H0-h)*B,2**128)-2*F(w)
        assert nominal*M_LO > 2*A+4*m+40
        assert beta<2**40*raw[-2]
        dom[w] = str(F(nominal.numerator*2**64//nominal.denominator,2**64))
    assert F(receipt["first_saving"]) < F(1,15)
    assert 3*8**15 < 9**15
    w, s = F(1,2**52), F(1,4)
    assert s0-2**48*F(17,8)*(w+F(3,M_LO))>s
    r0 = F(3**67,4900000000*2**74)
    price_to_seed = F(3,2)*F(14772,10000)*r0*r0
    hold_w = F(1,2**66)
    assert (s0-2**48*F(17,8)*(hold_w+F(3,M_LO)))*price_to_seed > F(raw[4])+F(1,2**14)
    seed0 = s*price_to_seed
    x = seed0*10000
    Fplus = F(x.numerator//x.denominator-1,10000)
    assert seed0-Fplus > F(1,2**14)
    scalar = 85*sum(F(1,32**j) for j in range(32))*2**87*F(9,28)*F(2867419999,10**25)**2/F(3665609,10**6)**2
    beta = scalar*Fplus
    assert 21*beta<1
    assert 2*beta > scalar*F(raw[4])
    # Positive floors have ln(n/t) > 2^40, even at the full cutoff.
    assert F(K-2,2)*M_LO-2*(A+w*M_LO)-2**71-160 > 2**144
    return dict(dominance_margin_per_M_rounded_down=dom,
                same_denominator_prefix_fraction=str(hold_w), first_prefix_fraction=str(w), scaled_reserve=str(s),
                seed=str(Fplus), beta_10_15_floor=int(beta*10**15),
                D_filtered_over_D32=str(F(raw[4])/Fplus))


if __name__ == "__main__":
    receipt=json.loads((ROOT/"lau-density-indexed-617121120.json").read_text())
    print(json.dumps(certificate(receipt),indent=2))
