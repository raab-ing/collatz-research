#!/usr/bin/env python3
"""Directed phase-mean tangent and split-ladder charge."""
import json
from fractions import Fraction as F
from lau_density_shared_overshoot_phase import phase_data
from lau_density_refit_phase_tangents import MIX,ceil_div
from lau_density_phase_survival_caps import REFIT
from lau_density_phase_cutoff_recipes import tangent_total
from lau_density_quadratic_record import ceilcbrt

REF_LARGE=((0,14039),(21,547747),(54,62098),(81,38331),
           (85,22151),(88,72615),(92,237285),(93,54310))
ETA=F(16851,20000)
PRICE=F(19189,1000)

def constrained(table,constant,lo):
    assert sum(w for _,w in REF_LARGE)==2**20
    ticks=[constant]*len(lo)
    for row in table:
        T=max(1,ceilcbrt(ceil_div(sum(w*row[i] for i,w in REF_LARGE),2**20)))
        for i,Y in enumerate(row):
            ticks[i]+=ceil_div((2*T**3+Y)<<16,3*T*T)
    dual=[F(n,2**36)+PRICE*(ETA-l) for n,l in zip(ticks,lo)]
    i=dual.index(max(dual))
    return i,dual[i]

def certificate():
    table,c,_,_,lo,hi,changed=phase_data(MIX,survival=(100,4))
    _,uniform=tangent_total(table,c,REFIT)
    assert changed==612 and uniform==F(6890683568773,68719476736)
    i,v=constrained(table,c,lo)
    assert i==81 and v==F(402244664735636063,4026531840000000)
    q=F(4911,5000)
    tail=F(9,100)*q**641*(641/(1-q)+q/(1-q)**2)
    S_U,S_L=F(25077,250),F(49967,500)
    z_U,z_L=F(282557,500000),F(8797,15625)
    assert uniform+tail<S_U and v+tail<S_L
    assert 3*S_U**3<2**24*z_U**3 and 3*S_L**3<2**24*z_L**3
    L,w,c0=F(19237,5000),F(48817,50000),F(125992105,10**8)
    A_U,A_L=(2**8*z*L for z in (z_U,z_L))
    assert (1+1/L)**3<2 and A_U>50 and c0**3>2
    assert A_U>A_L and 26**3>16000 and 1-A_U+26*(A_U-A_L)<0
    a_U,a_L=(F(53,100)*8*c0*(L/4)*z for z in (z_U,z_L))
    K=F(186487,50000)
    assert a_L*w+ETA*w**-3<K
    assert F(951,1000)*a_U*w+F(481,500)*w**-3<K and K*w**3>1
    base=85*F(1057,1024)*2**87*F(9,28)/K**2
    assert base*F(4727,100)*F(260679,10**20)**2>F(100769,10**6)
    assert base*F(619,20)*F(858108,10**21)**2>F(7149,10**6)
    assert 2*33+5+87==158
    return dict(min_barrier=8000,mean_cap=str(ETA),phase_price=str(PRICE),
                reference_weights_2pow20=dict(REF_LARGE),worst_dual_bin=i,
                worst_dual_phase_interval=[str(lo[i]),str(hi[i])],
                finite_large_upper=str(v),finite_uniform_upper=str(uniform),
                weighted_large_sum_upper=str(S_L),weighted_uniform_sum_upper=str(S_U),
                weak_K_upper="(186487/50000)*2^33",annular_coefficient="100769/1000000",
                conditional_five_skew_coefficient="7149/1000000",log2_addend=158)


if __name__=="__main__":
    print(json.dumps(certificate(),indent=2))
