#!/usr/bin/env python3
"""Exact scalar replay of the direct stopped-delay Chernoff sum."""
from fractions import Fraction as F
import json


def certificate():
    # sqrt(3)/(2sqrt(2)-1) < 19/20.
    assert 2049**2>2*1444**2
    assert 2 < F(3,2)**2
    assert 5*F(20,19)<6
    epsilon=F(1,60)
    decay=F(1,20)-epsilon
    assert 1+2/epsilon==121 and 1+1/decay==31
    assert 12*F(2,5)**3==F(96,125)
    cap=6*121**2*(516+528*31+F(576,125)*31**4)
    assert cap<2**39
    assert F(5,4)**3<2 and 127**3>4*80**3
    assert F(39+6-74,3)+62-F(38,3)-38==F(5,3)
    w=F(23,20)
    assert F(53,100)*F(127,40)*w+w**(-3)<F(13,5)
    mass=F(947473,10**18)
    assert F(947474,10**18)-F(4097,10**29)>mass
    assert 85*F(91,50)*F(1057,1024)*2**87*F(9,28)*F(5,13)**2*mass**2>1054
    add=2*38+5+87
    assert F(1054,750)*2**(170-add)>5
    return dict(negative_half_moment_upper="19/20",delay_probability_envelope="6K*exp(-l/20)",
                holder_exponent=str(epsilon),delay_cubic_upper=str(cap),
                single_shell_cube_exponent=39,summed_shell_cube_exponent=45,
                weak_endpoint_K_upper="(13/5)*2^38",fixed_suffix_annular_coefficient=1054,
                log2_addend=add,denominator_improvement_vs_352="2108/375")


if __name__=="__main__":
    print(json.dumps(certificate(),indent=2))
