#!/usr/bin/env python3
"""Exact replay of the shifted clipping budget on the frozen-prefix census."""
from fractions import Fraction as F
from math import isqrt
import json


def certificate():
    j,d=80,37
    n=2**j+100*(j+1)
    w=j+1-d
    U=isqrt((81*n*w-1)//25)+1
    assert 25*(U-1)**2<81*n*w<=25*U**2
    assert n*w>F(15,2)**2
    sup=(20*w+2)*(2*U+1)
    assert F(sup,2**57)**2<F(37,125)**3
    a=F(36,35)
    assert (2-a)*j+a*d>4
    assert F(36*d,105)==12+F(24,35)
    assert 2**24*8**35<13**35
    assert 2**80*3**105>5**105
    assert 2*(F(1,3)+F(1,81))>F(69,100)
    assert 1+F(10500,69)<154
    assert F(13,8)*2**18*F(3,5)*(154**2+(j+1-d)*154)<2**33
    norm=F(37,125)+F(1,256)+F(1,32)
    assert F(1,2**62)+norm*F(127,80)<F(53,100)
    mass=F(947473,10**18)
    assert F(133,50)*F(1057,1024)*2**82*F(9,28)*F(100,53)**2*mass**2>F(68,5)
    return dict(initial_residual_exponent=j, shift=d, initial_degree_window=U,
                initial_linf_upper=sup, initial_scaled_l3_upper="37/125",
                fourier_sum_l3_upper="2^30", shifted_clip_sum_l3_upper="2^33",
                scaled_total_l3_upper=str(norm),weak_endpoint_K_upper="(53/100)*2^62",
                annular_seed_coefficient="68/5",log2_addend=211,
                denominator_improvement_factor="680/253")


if __name__=="__main__":
    print(json.dumps(certificate(),indent=2))
