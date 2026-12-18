#!/usr/bin/env python3
"""Exact stopped-shell charges with a support-weighted recipe selector."""
import json
from fractions import Fraction as F
from lau_density_quadratic_record import ceilcbrt
from lau_density_shared_overshoot_phase import phase_data
from lau_density_refit_phase_tangents import MIX, ceil_div


def tangent_total(table,constant,anchors):
    assert sum(w for _,w in anchors)==2**20
    totals=[constant]*96
    for row in table:
        T=max(1,ceilcbrt(ceil_div(sum(w*row[i] for i,w in anchors),2**20)))
        den=3*T*T
        for i,Y in enumerate(row):
            totals[i]+=ceil_div((2*T**3+Y)<<16,den)
    i=totals.index(max(totals))
    return i,F(totals[i],2**36)


ANCHORS=((13,250758),(21,252950),(54,3044),(81,84832),
         (85,33011),(92,189245),(93,234736))


def certificate():
    table,constant,_,_,lo,hi,changed=phase_data(MIX)
    assert changed==607
    _,old_ref=tangent_total(table,constant,MIX)
    i,value=tangent_total(table,constant,ANCHORS)
    assert i==92 and value==F(3509463792785,34359738368)
    assert old_ref==F(7079385254949,68719476736)
    q=F(4911,5000)
    tail=F(9,100)*q**641*(641/(1-q)+q/(1-q)**2)
    S,z=F(4087,40),F(287817,500000)
    assert value+tail<S and 3*S**3<2**24*z**3
    L,w,c=F(19237,5000),F(24037,25000),F(125992105,10**8)
    K=F(947939,250000)
    assert (1+1/L)**3<2 and L*z*2**8>50 and c**3>2
    a=F(53,100)*8*c*(L/4)*z
    assert a*w+F(16851,20000)*w**(-3)<K
    assert F(951,1000)*a*w+F(481,500)*w**(-3)<K and K*w**3>1
    scalar=85*F(374,10)*F(1057,1024)*2**87*F(9,28)*F(107960,10**19)**2/K**2
    assert scalar>F(1323,1000) and 2*33+5+87==158
    return dict(recipe_weights_2pow20=dict(MIX),anchor_weights_2pow20=dict(ANCHORS),
                changed_recipes=changed,worst_bin=i,worst_phase_interval=[str(lo[i]),str(hi[i])],
                finite_with_prior_anchors=str(old_ref),finite_upper=str(value),
                weighted_sum_upper=str(S),weak_K_upper="(947939/250000)*2^33",
                annular_coefficient="1323/1000",log2_addend=158)


if __name__=="__main__":
    print(json.dumps(certificate(),indent=2))
