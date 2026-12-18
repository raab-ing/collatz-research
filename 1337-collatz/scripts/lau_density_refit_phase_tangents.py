#!/usr/bin/env python3
"""Exact common-mixture anchors; the actual phase distribution is arbitrary."""
import json
from fractions import Fraction as F
from lau_density_quadratic_record import ceilcbrt
from lau_density_shared_overshoot_phase import phase_data


MIX = ((21,373474),(24,10389),(26,164322),(54,19703),
       (71,6344),(85,194098),(92,15984),(93,264262))


def ceil_div(a,b):
    return -(-a//b)


def certificate():
    table, constant, prior, unphased, lo, hi = phase_data()
    assert F(unphased,2**20)==F(123553687,1048576)
    assert F(max(prior),2**36)==F(917456867993,8589934592)
    assert sum(w for _,w in MIX)==2**20
    totals=[constant]*len(prior)
    relaxation_lower=F(constant,2**36)-F(641,2**20)
    for row in table:
        T=max(1,ceilcbrt(ceil_div(sum(w*row[i] for i,w in MIX),2**20)))
        relaxation_lower+=F(T-1,2**20)
        den=3*T*T
        for i,Y in enumerate(row):
            totals[i]+=ceil_div((2*T**3+Y)<<16,den)
    i=totals.index(max(totals))
    value=F(totals[i],2**36)
    q=F(4911,5000)
    tail=F(9,100)*q**641*(641/(1-q)+q/(1-q)**2)
    S,z=F(104653,1000),F(294797,500000)
    assert value+tail<S and 3*S**3<2**24*z**3
    assert value-relaxation_lower<F(1,500)
    L,w,c=F(19237,5000),F(948,1000),F(125992105,10**8)
    K=F(96523,25000)
    assert (1+1/L)**3<2 and L*z*2**8>50 and c**3>2
    a=F(53,100)*8*c*(L/4)*z
    assert a*w+F(16851,20000)*w**(-3)<K
    assert F(951,1000)*a*w+F(481,500)*w**(-3)<K and K*w**3>1
    scalar=85*F(374,10)*F(1057,1024)*2**87*F(9,28)*F(107960,10**19)**2/K**2
    assert scalar>F(319,250) and 2*33+5+87==158
    return dict(reference_weights_2pow20=dict(MIX),
                worst_bin=i,worst_phase_interval=[str(lo[i]),str(hi[i])],
                finite_upper=str(value), fixed_table_relaxation_lower=str(relaxation_lower),
                weighted_sum_upper=str(S), weak_K_upper="(96523/25000)*2^33",
                annular_coefficient="319/250", log2_addend=158)

if __name__=="__main__":
    print(json.dumps(certificate(),indent=2))
