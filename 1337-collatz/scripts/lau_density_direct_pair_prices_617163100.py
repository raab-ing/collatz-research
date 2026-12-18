#!/usr/bin/env python3
"""Exact scalar transfer from the directed pair-debit histogram."""
import json
from fractions import Fraction as F
from pathlib import Path

from lau_density_pooled_overlap_617163100 import certificate as previous
from lau_density_record_layer_cake import certificate as endpoint


def certificate():
    old, tail = previous(), endpoint()
    assert (tail["annular_coefficient"], tail["log2_addend"]) == (3604,160)
    root = Path(__file__).resolve().parents[1] / "results"
    new = json.loads((root / "lau-density-projected-pair-histogram-617163100.json").read_text())
    ref = json.loads((root / "lau-density-fclosing-centered-fixed-suffix-617163100.json").read_text())
    h = new["seed"].pop("pair_debit_bins")
    allocated = F(new["seed"].pop("pair_debit_total"))
    assert new == ref
    s = ref["seed"]
    m, A, S = int(s["k"])-5, F(34828,2048), 700000000
    assert sum(n for j,n in h) == m and len(h)==267
    assert all(0<=j<=373 and n>0 for j,n in h)
    assert [j for j,n in h] == sorted({j for j,n in h})
    assert allocated <= sum(F(j*n,64) for j,n in h)
    p = F(1017314,1000000)
    assert p**64>3
    cap = F(89991,1000)
    x = F(s["tail_charged_gate_floor"])*F(109861228,10**8)
    v = 1/(F(3**67,4900000000*2**74)*(1+x+x*x/2))
    assert 1+v*sum(n*p**j for j,n in h)/m < cap
    def reserve(a):
        return 1-v-cap*m*a*a/2**61-F(26,S)
    assert reserve(A)>F(7,2**25)>reserve(A+F(1,2048))>0
    assert A/2**30 < F(1,16)
    assert 2*m*(A-F(17639,2048))/2**30 > 2490+F(1,4)
    assert F(1,4)*2**145 > 2*m
    return dict(width=old["width"], nonempty_pair_debit_bins=len(h),
                direct_pair_cap_per_pair=str(cap), conditional_last_cap=26,
                pair_overlap_scale="34828*2^-41", end_strip_scale="1/700000000",
                legal_mass_lower="7*q/2^25", R=old["R"], annular_coefficient=3604,
                log2_addend=160, effective_denominator_ratio_vs_365="<2^(-2490*M)")


if __name__ == "__main__":
    print(json.dumps(certificate(),indent=2))
