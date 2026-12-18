#!/usr/bin/env python3
"""Exact directed replay of the threshold-exact survival and the optimized record tail."""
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
    Q,J=2**60,640
    Kmax=(J+6)//7+10
    high=[550*Q]*(Kmax+1)
    # Each (t,a) bounds the same weighted tail. Round powers upward.
    for a0 in range(4,55):
        a=F(a0,100)
        exp_low=sum(a**i/z for i,z in enumerate((1,1,2,6,24,120,720,5040,40320)))
        fac=1/exp_low
        p=powers(fac.numerator,fac.denominator,Kmax,Q)
        for t0 in range(max(a0+1,15),56):
            t=F(t0,100)
            z=(1+(F(3,4)/(t-a))**2)/((1-t/3)*(1-7*t/4))
            num,den=z.numerator,z.denominator
            for k in range(Kmax+1):
                high[k]=min(high[k],(num*p[k]+den-1)//den)

    P3=[3**i for i in range(J+1)]
    caps=[(3*p-1).bit_length()-2 for p in P3]
    lo2=[p.bit_length() for p in P3]
    total=ceilcbrt(high[0])
    for m in range(J):
        pm=P3[m]
        G=lo2[m]
        coeffs=[]
        while 4*(1<<G)<9*pm:
            P=[1]
            for i in range(1,m+1):
                # Both 3^(m-i)*2^h<2^G and 2^(h+1)<3^(i+1).
                cap=min(caps[i],G-lo2[m-i])
                row,prefix=[0],0
                for d in range(1,cap+1):
                    if d<=len(P):
                        prefix+=P[d-1]
                    row.append(prefix)
                P=row
            plain=weighted=0
            for d in range(m,min(G,len(P))):
                plain+=P[d]
                weighted+=P[d]<<(G-d)
            coeffs.append((6*pm*plain,9*pm*weighted,2*4**(G+1)))
            G+=1
        j=m+1
        bound=high[0]
        for k in range(1,(j+6)//7+11):
            loc=max(((a+b*k)*(1+k*k)*Q+c-1)//c for a,b,c in coeffs)
            bound=min(bound,loc+high[k])
        total+=ceilcbrt(bound)
    finite=F(total,2**20)
    g=F(60,61)
    tail=g**(J+1)*(F(J+11)/(1-g)+g/(1-g)**2)
    assert finite<235 and tail<F(11,10) and finite+tail<236
    assert 6*236**3<2**27*F(419,500)**3
    assert (1+F(20,77))**3<2
    assert F(27+6-74,3)+62-F(34,3)-34==3
    w=F(24,25)
    assert F(53,100)*8*F(77,80)*F(419,500)*w+w**(-3)<F(883,200)
    mass=F(947473,10**18)
    mult=85*7*F(53,25)*F(1057,1024)*2**87*F(9,28)*mass**2/F(883,200)**2
    assert mult>2982 and 2*34+5+87==160
    return dict(finite_upper=str(finite),tail_upper="11/10",sum_upper="236",
                shell_charge="6*236^3",weak_K_upper="(883/200)*2^34",
                annular_coefficient=2982, log2_addend=160)


if __name__=="__main__":
    print(json.dumps(certificate(),indent=2))
