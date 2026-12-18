#!/usr/bin/env python3
"""Exact fine-histogram overlap reserve and overshoot-secant-endpoint splice."""
import json
from fractions import Fraction as F
from pathlib import Path

from lau_density_fclosing_inner_census_617162931 import certificate as old_seed


def certificate():
    root = Path(__file__).resolve().parents[1] / "results"
    hist = json.loads((root / "lau-density-inserted-pair-histogram-617162931.json").read_text())
    ref = json.loads((root / "lau-density-fclosing-inserted-grid-617162931.json").read_text())
    s = hist["seed"]
    h = s.pop("pair_debit_bins")
    actual = F(s.pop("pair_debit_total"))
    assert hist == ref
    k, m = int(s["k"]), int(s["k"])-5
    assert (len(h), sum(n for j,n in h)) == (1005,m)
    assert [j for j,n in h] == sorted({j for j,n in h})
    assert all(65<=j<=2979 and n>0 for j,n in h)
    assert actual <= sum(F(j*n,512) for j,n in h)
    p = F(1002149,10**6)
    assert p**512 > 3
    delta = F(s["tail_charged_gate_floor"])
    assert delta == F(97602528414666519715,2**79)
    x = delta*F(109861228,10**8)
    v = 1/(F(3**67,4900000000*2**74)*(1+x+x*x/2))
    weights=[]
    for j,n in h:
        C=1+v*p**j
        z=2**20//C
        assert 1<=z<=2**20 and C*z*z<=2**20*z
        weights.append((n,z))
    Z=sum(n*z for n,z in weights)
    assert Z==6203456642331666
    lam=F(214819,256)
    def reserve(a):
        return 1-v-a*a*Z/2**81
    assert reserve(lam)>F(1,2**24)>reserve(lam+F(1,256))
    assert 1<lam<2**14
    assert 2*(lam*Z/2**50-F(4*m,2**30))>8060+F(1,16)
    assert 2**141>4*m+14
    old = old_seed()
    R = old["R"] - 14
    assert old["R"] == 155819423333075305024 and R == 155819423333075305010
    tail = json.loads((root / "lau-density-overshoot-secant-record.json").read_text())
    assert (tail["annular_coefficient_at_first_hit_55_over_2"], tail["log2_addend"]) == (4404, 158)
    # Tightened relative ladder, at the same shell-tail cutoff.
    g = F(60,61)
    charge = F(tail["finite_upper"]) + F(9,8)*g**641*(651/(1-g)+g/(1-g)**2)
    assert charge==F(124612921,1048576)+F(9,8)*g**641*(651/(1-g)+g/(1-g)**2)
    K3,w,c = F(9678581,12500000),F(931703,1000000),F(125992105,10**8)
    assert F(9,2)*charge**3 < 2**24*K3**3 and c**3>2
    K = F(53,100)*8*c*F(77,80)*K3*w+w**-3
    P = 85*F(55,2)*F(1057,1024)*2**87*F(9,28)*F(947473,10**18)**2
    assert 4404 < F(44045,10) < P/K**2 < 2**13
    return dict(width=old["width"],k=k,pair_bins=len(h),weighted_bin_sum=Z,
                min_weight=min(z for n,z in weights),max_weight=max(z for n,z in weights),
                lambda_overlap=str(lam),legal_mass_lower="q/2^24",H=0,R=R,
                annular_coefficient="44045/10",log2_addend=158,
                log2_denominator_drop_vs_379=">8060*M")


if __name__ == "__main__":
    print(json.dumps(certificate(),indent=2))
