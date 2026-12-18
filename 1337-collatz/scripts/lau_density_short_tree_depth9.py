#!/usr/bin/env python3
"""Integer-residue lower sum and clock budget for a protected short tree."""
import json
from fractions import Fraction as F
from pathlib import Path

L=9
MAX_E=14
RECEIPT="lau-density-fclosing-adaptive-halfsteps-617121250.json"


def certificate():
    values=[0,1,1]
    unit=1
    den_step=4**MAX_E
    charges=[9*4**(MAX_E-e) for e in range(1,MAX_E+1)]
    minima=[]
    for d in range(1,L+1):
        mod=3**(d+1)
        old=values
        values=[0]*mod
        unit*=den_step
        best=None
        for r in range(mod):
            if r%3==0:
                continue
            total=largest=0
            for e,charge in enumerate(charges,1):
                a=((r<<e)-1)%mod
                if a%9 not in (3,6):
                    continue
                assert a%3==0 and (a//3)%3!=0
                w=charge*old[a//3]
                total+=w
                largest=max(largest,w)
            values[r]=unit+total
            key=total-largest,r
            if best is None or key<best:
                best=key
        g=F(best[0],unit)
        minima.append(dict(depth=d,modulus=mod,worst_residue=best[1],gain=str(g)))
    assert g>F(2661362,10**9) and best[1]==50821
    assert F(minima[0]["gain"])==F(37017,2**24)
    assert F(minima[1]["gain"])>F(minima[0]["gain"])

    here=Path(__file__).resolve().parent
    p=here.parent/"results"/RECEIPT
    if not p.is_file():
        p=here/RECEIPT
    matched=json.loads(p.read_text())
    raw=matched["propagation"]
    seed=matched["seed"]
    k=159282923118
    assert (int(seed["k"]),seed["short_window"],seed["projection"],seed["credit"])==(
        k,617121186,496011157,417758729)
    census=p.with_name("lau-density-fclosing-skew-census-617121250.json")
    cut=json.loads(census.read_text())
    assert (cut["k"],cut["width"],cut["R"],cut["height_log2_discount"],cut["H"])==(
        k,617121186,155796847125506982837,252457460147,0)
    assert cut["pair_overlap_scale"]=="111175005638*2^-64"
    assert cut["legal_mass_lower"]=="3q/2^50"
    assert raw["B_bits"]==139 and F(raw["Z_final_lo"])-F(raw["fix_4_4_T_Jc_ub"])>F(1226849,10**21)
    assert F(cut["nonperiodic_seed_factor"])==F(7163,100)
    assert F(cut["uniform_after_siblings"])==F(350700,10**7)
    assert int(raw["D0"])==200929600000 and int(raw["d0"])==225708238272
    assert F(raw["fix_4_5_C_acc_ub"])<F(16981,100)
    assert F(raw["fix_4_5_C_ord_ub"])<F(43895,100)
    eps=F(1,10**12)
    assert F(raw["prop_7_1_linear_excess_ub"])<eps
    e0=F(31,108)
    u0=2**40
    assert 2**145-2**71>2**41+2*L+15

    lo,hi=5*L+16,5*L+17
    assert hi<4*int(raw["D0"])+4 and lo>MAX_E
    assert F(4,3)**2<2
    for c in (lo,hi):
        assert 6*(c-L-2)>c+1+15*L and 2*(c-L-2)>L+1
    height_bits=14*L+hi
    total_upper=sum(F(16,3)**d for d in range(L+1))
    assert total_upper<2**(3*(L+1)) and height_bits+3*(L+1)<2**145-2**71

    slack=[]
    for j,c,raw_c,lin,cost in (
        (1,170,F(16981,100),F(34881,10000),1),
        (3,439,F(43895,100),F(1046,100),15),
    ):
        a=(c-raw_c)*2**20-L*(4*j+raw_c+cost)
        b=(lin-j/e0-eps)*u0-L*(4*j+eps+cost)
        assert a>0 and b>0
        slack.append(dict(sublinear_reserve=str(a),linear_reserve=str(b)))
    K=F(3665609,10**6)
    exact_base=F(350165,10**7)
    uniform=F(351096,10**7)
    scalar=85*F(cut["nonperiodic_seed_factor"])*F(1057,1024)*2**87*F(9,28)*F(1226849,10**21)**2/K**2
    assert F(cut["annular_coefficient"])<exact_base<scalar
    assert F(cut["uniform_after_siblings"])<uniform<exact_base*(1+g)
    assert 3**50>2**79 and 4*k+1<6*(159152736600-2)
    return dict(max_exponent=MAX_E,rows=minima,protected_witness_exponents=[lo,hi],
                witness_height_strict_log2_factor=height_bits,min_log_source_ratio=u0,
                clock_slack=slack,base_annular_coefficient=str(exact_base),
                uniform_tree_coefficient=str(uniform))


if __name__=="__main__":
    print(json.dumps(certificate(),indent=2))
