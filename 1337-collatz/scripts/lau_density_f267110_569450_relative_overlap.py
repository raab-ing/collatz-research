#!/usr/bin/env python3
"""Exact overlap and annular arithmetic on the 569.450B Fourier-267110 ridge."""
from fractions import Fraction as F
from math import floor
import json

from lau_density_fixed_suffix_mass_transfer import log_interval


def certificate():
    L,k=1234300000,441847370157
    m=k-4
    assert 3**17*2**20>5**20
    loss=F(121*m*(1+3**18),2**75)
    assert loss<F(11,20)
    assert F(3,5)-F(11,20)==F(1,20)
    gain=11*m-35*2**37
    assert gain==49957700163>0 and gain*2**100>2*m*2**37

    l2,u2=log_interval(F(2))
    ln32,up32=log_interval(F(3,2))
    lo,hi=1+ln32/u2,1+up32/l2
    q=(k-2)*L-k
    f=floor(q*lo)
    assert f==floor(q*hi)==864394499472121842590
    assert q*lo-f>F(41,50) and 2**41*50**50>88**50
    assert floor(k*lo)==floor(k*hi)==700311512741
    assert F(3,2)*F(88,50)-F(263,100)==F(1,100)

    mass=F(318632,10**18)
    assert F(318633,10**18)-F(1001,10**29)>mass
    factor=F(1057,1024)*2**96*F(900,28*489**2)*mass*mass
    assert factor>F(111,100)
    assert F(111,100)*F(263,100)>F(29,10)
    return dict(width=L,k=k,R=k-2+f,conditional_selector_lower="3/5",
                pair_debit_upper="11/20",retained_selector_lower="1/20",
                pair_debit_numerator=loss.numerator,pair_debit_denominator=loss.denominator,
                compression_height_gain_in_M=35,count_factor="29/10")


if __name__=="__main__":
    print(json.dumps(certificate(),indent=2))
