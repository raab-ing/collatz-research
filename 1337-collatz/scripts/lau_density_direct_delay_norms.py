#!/usr/bin/env python3
"""Exact directed replay of the direct delayed-norm sum."""
import json
from fractions import Fraction as F


def powers(num, den, n, Q):
    out = [Q]
    for _ in range(n):
        out.append((num*out[-1]+den-1)//den)
    return out


def ceilcbrt(x):
    lo, hi = 0, 1
    while hi**3 < x:
        hi *= 2
    while lo+1 < hi:
        mid = (lo+hi)//2
        if mid**3 >= x:
            hi = mid
        else:
            lo = mid
    return hi


def certificate(first_hits=F(109, 50)):
    r = F(9473,10000)
    p = (9-3/r**2)/4
    assert p > 0 and p*p > 2
    assert 2*(1+F(3,2))<6*r
    assert sum(F(2,5)**i / z for i,z in enumerate((1,1,2,6,24))) > F(1000,671)
    Q, J = 2**60, 512
    a = powers(9473,10000,J,Q)
    # b uses denominator 1000, since exp(-2/5)<671/1000.
    b = powers(671,1000,(J+6)//7+10,Q)
    s = ceilcbrt(550*Q)
    for j in range(1,J+1):
        d = min([550*Q]+[6*(k+k**3)*a[j]+550*b[k]
                         for k in range(1,(j+6)//7+11)])
        s += ceilcbrt(d)
    finite = F(s,2**20)
    assert finite < 781
    # Coefficientwise (j+10)^3 >= 562+6(j+1)/8+6((j+1)/8)^3.
    assert all(a>b for a,b in zip((1000,300,30,1),
           (562+F(6,8)+F(6,512),F(6,8)+F(18,512),F(18,512),F(6,512))))
    q=F(60,61)
    tail=q**(J+1)*(F(J+11)/(1-q)+q/(1-q)**2)
    assert tail < 8
    assert 6*789**3 < 2**32 * F(883,1000)**3
    assert (1+F(20,77))**3<2
    assert F(32+6-74,3)+62-F(36,3)-36==2
    w=F(57,50)
    assert F(53,100)*4*F(77,80)*F(883,1000)*w+w**(-3)<F(273,100)
    mass=F(947473,10**18)
    multiplier=85*first_hits*F(1057,1024)*2**87*F(9,28)*mass**2/F(273,100)**2
    return dict(finite_upper=str(finite),tail_upper="8",sum_upper="789",
                shell_charge="6*789^3",weak_K_upper="(273/100)*2^36",
                annular_coefficient=(multiplier.numerator-1)//multiplier.denominator,
                log2_addend=164)


if __name__=="__main__":
    import sys
    print(json.dumps(certificate(F(sys.argv[1])) if len(sys.argv)>1 else certificate(),indent=2))
