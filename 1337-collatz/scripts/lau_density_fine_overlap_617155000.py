#!/usr/bin/env python3
"""Exact fine-histogram overlap reserve and finite-ladder endpoint splice."""
import json
from fractions import Fraction as F
from pathlib import Path

from lau_density_fclosing_retuned_census_617155000 import certificate as old_seed


def certificate():
    root = Path(__file__).resolve().parents[1] / "results"
    hist = json.loads((root / "lau-density-mass-edge-histogram-617155000.json").read_text())
    ref = json.loads((root / "lau-density-fclosing-retuned-period-617155000.json").read_text())
    s = hist["seed"]
    h = s.pop("pair_debit_bins")
    actual = F(s.pop("pair_debit_total"))
    assert hist == ref
    k, m = int(s["k"]), int(s["k"])-5
    assert (len(h), sum(n for j,n in h)) == (1002,m)
    assert [j for j,n in h] == sorted({j for j,n in h})
    assert all(65<=j<=2979 and n>0 for j,n in h)
    assert actual <= sum(F(j*n,512) for j,n in h)
    p = F(1002149,10**6)
    assert p**512 > 3
    delta = F(s["tail_charged_gate_floor"])
    assert delta == F(6758708462488503688865,2**80)
    x = delta*F(109861228,10**8)
    v = 1/(F(3**67,4900000000*2**74)*(1+x+x*x/2))
    weights=[]
    for j,n in h:
        C=1+v*p**j
        z=2**20//C
        assert 1<=z<=2**20 and C*z*z<=2**20*z
        weights.append((n,z))
    Z=sum(n*z for n,z in weights)
    assert Z==6102097836089347
    lam=F(448397,256)
    def reserve(a):
        return 1-v-a*a*Z/2**81
    assert reserve(lam)>F(1,2**30)>reserve(lam+F(1,256))
    assert 1<lam<2**14
    assert 2*(lam*Z/2**50-F(10*m,2**30))>16043+F(1,32)
    assert 2**140>4*m+21
    old = old_seed()
    R = old["R"] - 21
    assert old["R"] == 154546381785722481263 and R == 154546381785722481242
    tail = json.loads((root / "lau-density-finite-ladder-tail.json").read_text())
    assert (tail["annular_coefficient"],tail["log2_addend"])==("403/5000",158)
    g = F(60,61)
    charge = F(62442119,524288)+F(9,8)*F(1144715,10**6)*g**641*(651/(1-g)+g/(1-g)**2)
    z,w,c,L = F(8485689,12500000),F(922637,10**6),F(125992105,10**8),F(19237,5000)
    assert 3*charge**3 < 2**24*z**3 and c**3>2 and (1+1/L)**3<2
    assert 2**8*z*L > 50
    A=F(53,100)*8*c*(L/4)*z
    K=max(A*w+F(16851,20000)*w**-3,F(951,1000)*A*w+F(481,500)*w**-3)
    assert K*w**3>1
    P=85*F(339,10)*F(1057,1024)*2**87*F(9,28)*F(316734,10**20)**2
    assert F(403,5000) < F(40301,500000) < P/K**2 < 1
    return dict(width=old["width"],k=k,pair_bins=len(h),weighted_bin_sum=Z,
                min_weight=min(z for n,z in weights),max_weight=max(z for n,z in weights),
                lambda_overlap=str(lam),legal_mass_lower="q/2^30",H=0,R=R,
                annular_coefficient="40301/500000",log2_addend=158,
                log2_denominator_drop_vs_386=">16043*M")


if __name__ == "__main__":
    print(json.dumps(certificate(),indent=2))
