#!/usr/bin/env python3
"""Exact directed replay of the local tilted crossing sum."""
import json
from math import comb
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


def certificate():
    r = F(9473,10000)
    v = (9-3/r**2)/4
    assert v>0 and v*v>2
    assert F(140,99)**2<2<F(99,70)**2
    assert F(3,2)*(1+F(99,70))/r<F(383,100)
    assert 1/(2*F(140,99)-1)/r<F(58,100)
    q, p = F(353554,10**6), F(646447,10**6)
    assert 8*(1-p)**2 < 1 < 8*q*q
    assert sum(F(2,5)**i / z for i,z in enumerate((1,1,2,6,24))) > F(1000,671)

    Q, J = 2**60, 512
    ar = powers(9473,10000,J,Q)
    et = powers(671,1000,(J+6)//7+10,Q)
    s = ceilcbrt(550*Q)
    for j in range(1,J+1):
        m=j-1
        mode=int((m-1)*q/(1-q)) if m else 0
        atom=min(1,comb(m+mode-1,mode)*p**m*q**mode) if m else F(1)
        # Ceil the tilted atom before multiplying the fixed-scale bounds.
        atom_up=(atom.numerator*Q+atom.denominator-1)//atom.denominator
        d=550*Q
        for k in range(1,(j+6)//7+11):
            delta=400*Q
            num=3*(383*k+58)*(1+k*k)*ar[j]*atom_up
            d=min(d,(num+delta-1)//delta+550*et[k])
        s+=ceilcbrt(d)
    finite=F(s,2**20)
    assert finite < 414
    g=F(60,61)
    tail=g**513*(F(523)/(1-g)+g/(1-g)**2)
    assert tail < 8 and 6*422**3<2**29*F(944,1000)**3
    assert (1+F(20,77))**3<2<F(63,50)**3
    assert F(29+6-74,3)+62-F(35,3)-35==F(7,3)
    w=F(26,25)
    assert F(53,100)*4*F(63,50)*F(77,80)*F(944,1000)*w+w**(-3)<F(683,200)
    mass=F(947473,10**18)
    mult=85*F(53,25)*F(1057,1024)*2**87*F(9,28)*mass**2/F(683,200)**2
    assert mult>712 and 2*35+5+87==162
    return dict(finite_upper=str(finite),tail_upper="8",sum_upper="422",
                shell_charge="6*422^3",weak_K_upper="(683/200)*2^35",
                annular_coefficient=712,log2_addend=162)


if __name__=="__main__":
    print(json.dumps(certificate(),indent=2))
