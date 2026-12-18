#!/usr/bin/env python3
"""Exact scalar replay of stopped-support delays and the compatible census."""
from fractions import Fraction as F
import json


def certificate():
    e=F(1,192)
    decay=F(1,64)-e
    assert decay==F(1,96)
    assert 1+2/e==385 and 1+1/decay==97
    delay_cubic=6*385**2*(516+532*97+F(6,32)*97**4)
    assert delay_cubic<2**44
    assert F(5,4)**3<2
    # Relative Minkowski ladder, then choose the real cap.
    assert 44+6==50
    assert F(50-74,3)+62-F(39,3)-39==2
    w=F(109,100)
    assert 4*F(53,100)*w+w**(-3)<F(3083,1000)
    mass=F(947473,10**18)
    assert F(947474,10**18)-F(4097,10**29)>mass
    assert 85*F(91,50)*F(1057,1024)*2**87*F(9,28)*F(1000,3083)**2*mass**2>750
    add=2*39+5+87
    assert 180-add==10
    return dict(holder_exponent=str(e),delay_cubic_upper=str(delay_cubic),
                single_shell_cube_exponent=44,summed_shell_cube_exponent=50,
                weak_endpoint_K_upper="(3083/1000)*2^39",
                fixed_suffix_annular_coefficient=750, log2_addend=add,
                denominator_improvement_vs_351="2^10")


if __name__=="__main__":
    print(json.dumps(certificate(),indent=2))
