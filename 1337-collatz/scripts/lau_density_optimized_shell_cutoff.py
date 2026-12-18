#!/usr/bin/env python3
"""Exact scalar replay of the relative shell sum and optimized weak cutoff."""
from fractions import Fraction as F
import json


def certificate():
    # Cube-root shell coefficient from §22, keeping the dyadic ladder relative to B.
    assert F(5,4)**3 < 2
    shell_cube_exponent=64+6
    # At B=(109/100)^3*2^-44*u^-1/2, the two terms share sqrt(u).
    w=F(109,100)
    lam=w**3
    k=4*F(53,100)*w+1/lam
    assert k<F(3083,1000)
    # For B<1 the probability bound 1 costs only the second term.
    assert 1/lam < F(3083,1000)
    mass=F(947473,10**18)
    assert F(947474,10**18)-F(4097,10**29)>mass
    c=85*F(91,50)*F(1057,1024)*2**87*F(9,28)*F(1000,3083)**2*mass**2
    assert c>750
    add=88+5+87
    assert F(750,790)*2**(211-add)>2**30
    return dict(shell_cube_exponent=shell_cube_exponent,
                cutoff_scale=str(lam)+"*2^-44",
                weak_endpoint_K_upper="(3083/1000)*2^44",
                fixed_suffix_annular_coefficient=750,log2_addend=add,
                denominator_improvement_vs_350="(75/79)*2^31")


if __name__ == "__main__":
    print(json.dumps(certificate(),indent=2))
