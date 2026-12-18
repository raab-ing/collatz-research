#!/usr/bin/env python3
"""Exact directed replay of the reverse survival in the crossing window."""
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


def certificate():
    Q, J = 2**60, 640
    assert sum(F(2,5)**i/z for i,z in enumerate((1,1,2,6,24))) > F(1000,671)
    et = powers(671,1000,(J+6)//7+10,Q)
    P, pm = [1], 1
    total = ceilcbrt(550*Q)
    for m in range(J):
        if m:
            pm *= 3
            cap = (3*pm-1).bit_length()-2
            row, prefix = [0], 0
            for d in range(1,cap+1):
                if d<=len(P):
                    prefix+=P[d-1]
                row.append(prefix)
            P=row
        # 3^m < 2^G < (9/4)*3^m.
        G=pm.bit_length()
        coeffs=[]
        while 4*(1<<G)<9*pm:
            plain=weighted=0
            for d in range(m,min(G,len(P))):
                plain+=P[d]
                weighted+=P[d]<<(G-d)
            coeffs.append((6*pm*plain,9*pm*weighted,2*4**(G+1)))
            G+=1
        j=m+1
        bound=550*Q
        for k in range(1,(j+6)//7+11):
            loc=max(((a+b*k)*(1+k*k)*Q+c-1)//c for a,b,c in coeffs)
            bound=min(bound,loc+550*et[k])
        total+=ceilcbrt(bound)
    finite=F(total,2**20)
    g=F(60,61)
    tail=g**(J+1)*(F(J+11)/(1-g)+g/(1-g)**2)
    assert finite < 286 and tail < 2
    assert 6*288**3 < 2**28*F(812,1000)**3
    assert (1+F(20,77))**3<2<F(63,50)**3
    assert F(28+6-74,3)+62-F(34,3)-34==F(10,3)
    w=F(23,25)
    assert F(53,100)*8*F(63,50)*F(77,80)*F(812,1000)*w+w**(-3)<F(257,50)
    mass=F(947473,10**18)
    mult=85*F(53,25)*F(1057,1024)*2**87*F(9,28)*mass**2/F(257,50)**2
    assert mult>314 and 2*34+5+87==160
    return dict(finite_upper=str(finite),tail_upper="2",sum_upper="288",
                shell_charge="6*288^3",weak_K_upper="(257/50)*2^34",
                annular_coefficient=314, log2_addend=160)


if __name__=="__main__":
    print(json.dumps(certificate(),indent=2))
