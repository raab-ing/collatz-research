#!/usr/bin/env python3
"""Exact earlier-phase restricted reverse survival at delays 1 through 100."""
import json
from fractions import Fraction as F
from lau_density_shared_overshoot_phase import phase_data
from lau_density_refit_phase_tangents import MIX
from lau_density_phase_cutoff_recipes import ANCHORS, tangent_total


REFIT=((21,411370),(54,53726),(81,42068),(85,48311),
       (88,6310),(92,293623),(93,193168))


def certificate():
    table,constant,_,_,lo,hi,changed=phase_data(MIX,survival=(100,4))
    assert changed==612
    _,old_ref=tangent_total(table,constant,ANCHORS)
    i,value=tangent_total(table,constant,REFIT)
    assert i==88 and value==F(6890683568773,68719476736)
    assert old_ref==F(1737688682743,17179869184)
    q=F(4911,5000)
    tail=F(9,100)*q**641*(641/(1-q)+q/(1-q)**2)
    S,z=F(25077,250),F(282557,500000)
    assert value+tail<S and 3*S**3<2**24*z**3
    L,w,c=F(19237,5000),F(6037,6250),F(125992105,10**8)
    K=F(233729,62500)
    assert (1+1/L)**3<2 and L*z*2**8>50 and c**3>2
    a=F(53,100)*8*c*(L/4)*z
    assert a*w+F(16851,20000)*w**(-3)<K
    assert F(951,1000)*a*w+F(481,500)*w**(-3)<K and K*w**3>1
    base=85*F(1057,1024)*2**87*F(9,28)/K**2
    assert base*F(374,10)*F(107960,10**19)**2>F(34,25)
    assert base*F(4727,100)*F(260679,10**20)**2>F(1,10)
    assert 2*33+5+87==158
    return dict(last_tightened_delay=100,fine_bins_per_cap=4,
                anchor_weights_2pow20=dict(REFIT),changed_recipes=changed,worst_bin=i,
                worst_phase_interval=[str(lo[i]),str(hi[i])],
                finite_with_prior_anchors=str(old_ref),finite_upper=str(value),
                weighted_sum_upper=str(S),weak_K_upper="(233729/62500)*2^33",
                annular_coefficient="34/25",conditional_adaptive_coefficient="1/10",
                log2_addend=158)


if __name__=="__main__":
    print(json.dumps(certificate(),indent=2))
