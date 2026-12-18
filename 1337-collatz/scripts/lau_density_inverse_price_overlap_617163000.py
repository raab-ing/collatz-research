#!/usr/bin/env python3
"""Replay the inverse-price overlaps for the refined 617163000 Fourier row."""
import json
from fractions import Fraction as F
from pathlib import Path

from lau_density_affine_record import certificate as endpoint
from lau_density_fclosing_inner_census_617163000 import certificate as old_seed


def certificate():
    root = Path(__file__).resolve().parents[1] / "results"
    hist = json.loads((root / "lau-density-inner-pair-histogram-617163000.json").read_text())
    ref = json.loads((root / "lau-density-fclosing-inner-grid-617163000.json").read_text())
    s = hist["seed"]
    h = s.pop("pair_debit_bins")
    actual = F(s.pop("pair_debit_total"))
    assert hist == ref
    k, m = int(s["k"]), int(s["k"])-5
    assert (len(h), sum(n for j,n in h)) == (271,m)
    assert [j for j,n in h] == sorted({j for j,n in h})
    assert all(11<=j<=373 and n>0 for j,n in h)
    assert actual <= sum(F(j*n,64) for j,n in h)
    p = F(1017314,10**6)
    assert p**64 > 3
    delta = F(s["tail_charged_gate_floor"])
    assert delta == F(34344076351329934042809,2**75)
    x = delta*F(109861228,10**8)
    v = 1/(F(3**67,4900000000*2**74)*(1+x+x*x/2))
    weights=[]
    for j,n in h:
        C=1+v*p**j
        z=2**20//C
        assert 1<=z<=2**20 and C*z*z<=2**20*z
        weights.append((n,z))
    Z=sum(n*z for n,z in weights)
    assert Z==14094887987184892
    lam=F(2288630,256)
    def reserve(a):
        return 1-v-a*a*Z/2**81-F(28,3000)
    assert reserve(lam)>F(1,8)>reserve(lam+F(1,256))
    assert 1<lam<2**14
    assert 2*(lam*Z/2**50-F(6*m,2**26))>195371+F(1,8)
    assert 2**142>4*m
    old, tail = old_seed(), endpoint()
    assert old["R"]==155706332520168909114
    assert (tail["annular_coefficient"],tail["log2_addend"])==(8874,160)
    return dict(width=old["width"],k=k,pair_bins=len(h),weighted_bin_sum=Z,
                min_weight=min(z for n,z in weights),max_weight=max(z for n,z in weights),
                lambda_overlap=str(lam),legal_mass_lower="q/8",R=old["R"],
                annular_coefficient=8874,log2_addend=160,
                log2_denominator_drop_vs_370=">195371*M")


if __name__ == "__main__":
    print(json.dumps(certificate(),indent=2))
