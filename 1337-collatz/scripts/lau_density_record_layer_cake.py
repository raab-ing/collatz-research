#!/usr/bin/env python3
"""Exact directed replay of the record layer cake in the stopped shell."""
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
    Q,J,Kmax=2**60,640,128
    prob=[Q]*(Kmax+1)
    area=[100*Q]*(Kmax+1)
    for t0 in range(5,56):
        t=F(t0,100)
        exp_low=sum(t**i/z for i,z in enumerate((1,1,2,6,24,120,720,5040,40320)))
        fac=1/exp_low
        e=powers(fac.numerator,fac.denominator,Kmax,Q)
        z=1/((1-t/3)*(1-7*t/4))
        for k,v in enumerate(e):
            p=z*v
            a=p*((2*k+F(1,3))/t+2/t**2)
            prob[k]=min(prob[k],-(-p.numerator//p.denominator))
            area[k]=min(area[k],-(-a.numerator//a.denominator))
    upper_w=[100*Q]*(Kmax+1)
    for a0 in range(4,55):
        a=F(a0,100)
        exp_low=sum(a**i/z for i,z in enumerate((1,1,2,6,24,120,720,5040,40320)))
        fac=1/exp_low
        e=powers(fac.numerator,fac.denominator,Kmax,Q)
        for t0 in range(max(a0+1,15),56):
            t=F(t0,100)
            dz=t-a
            z=(F(1,9)+1/(8*dz)+(F(3,4)/dz)**2)/((1-t/3)*(1-7*t/4))
            num,den=z.numerator,z.denominator
            for k,v in enumerate(e):
                upper_w[k]=min(upper_w[k],(num*v+den-1)//den)
    def record_charge(p):
        return min((p*(9*k*k+3*k+1)+8)//9+area[k]
                   for k in range(Kmax+1))
    P3=[3**i for i in range(J+1)]
    caps=[(3*p-1).bit_length()-2 for p in P3]
    lo2=[p.bit_length() for p in P3]
    total=ceilcbrt(min(record_charge(Q),upper_w[0]))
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
        p=Q
        split=upper_w[0]
        for k in range(1,Kmax+1):
            loc=max(((a+b*k)*Q+c-1)//c for a,b,c in coeffs)
            p=min(p,loc+prob[k])
            split=min(split,(loc*(9*k*k+3*k+1)+8)//9+upper_w[k])
        total+=ceilcbrt(min(split,record_charge(p)))
    finite=F(total,2**20)
    g=F(60,61)
    old_tail=g**641*(F(651)/(1-g)+g/(1-g)**2)
    assert (F(9,8)**3>F(4,3) and finite+F(9,8)*old_tail<229)
    assert F(9,2)*229**3<2**26*F(931,1000)**3
    assert (1+F(20,77))**3<2 and F(127,80)**3>4
    assert F(26+6-74,3)+62-F(34,3)-34==F(8,3)
    assert F(53,100)*4*F(127,80)*F(77,80)*F(931,1000)+1<F(502,125)
    mass=F(947473,10**18)
    mult=85*7*F(53,25)*F(1057,1024)*2**87*F(9,28)*mass**2/F(502,125)**2
    assert mult>3604 and 2*34+5+87==160
    return dict(finite_upper=str(finite),sum_upper="229",
                shell_charge="(9/2)*229^3",weak_K_upper="(502/125)*2^34",
                annular_coefficient=3604, log2_addend=160)


if __name__=="__main__":
    print(json.dumps(certificate(),indent=2))
