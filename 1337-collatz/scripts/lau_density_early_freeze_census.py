#!/usr/bin/env python3
"""Exact scalar replay for the earlier frozen-prefix weak-endpoint census."""
from fractions import Fraction as F
from math import isqrt
import json


def certificate():
    j=80
    ell=100*(j+1)
    residual=2**j
    n=residual+ell
    assert ell*2**60 < residual and j+2<=2*(j+1)
    assert 16384*(j+1) <= 25*residual
    assert 2*84**2*(1+F(1,2**60)) < 128**2
    assert residual*(j+1)>F(15,2)**2
    assert F(37,20)<F(18693,10000)
    assert F(36,35)*F(7,10)==F(18,25)<F(3,4)
    assert F(100,20)>2
    U=isqrt((81*n*(j+1)-1)//25)+1
    assert 25*(U-1)**2 < 81*n*(j+1) <= 25*U**2
    sup=(20*(j+1)+2)*(2*U+1)
    assert F(sup,2**57)**2 < F(68,125)**3
    # Fourier series: F_j = 2^(122/3) (j+2)^(4/3) 2^(-17j/60).
    assert (j+2)**80 < 2**(27*60-122*20+17*j)
    assert F(j+3,j+2)**80 / 2**17 < F(6,7)**60
    assert 7*2**27 < 2**30
    assert 2**7*(211**2+211) < 2**23
    norm=F(68,125)+F(1,256)+F(1,32768)
    assert 127**3 > 4*80**3
    assert F(1,2**62)+norm*F(127,80) < F(87,100)
    mass=F(947473,10**18)
    assert F(947474,10**18)-F(4097,10**29)>mass
    seed_factor=F(133,50)
    ann=F(1057,1024)*2**82*F(9,28)*F(100,87)**2*mass**2
    assert ann*seed_factor > F(253,50)
    return dict(initial_residual_exponent=j, initial_frozen_prefix=ell,
                initial_degree_window=U, initial_linf_upper=sup,
                scaled_initial_l3_upper="68/125",
                fourier_sum_l3_upper="2^30",clipping_sum_l3_upper="2^23",
                scaled_total_l3_upper=str(norm),weak_endpoint_K_upper="(87/100)*2^62",
                seed_factor=str(seed_factor),annular_seed_coefficient="253/50",
                log2_addend=211, count_coefficient_gain_vs_previous="253/150")


if __name__ == "__main__":
    print(json.dumps(certificate(),indent=2))
