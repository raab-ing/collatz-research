#!/usr/bin/env python3
"""Exact directed replay of the affine supersolution for the stopped record moment."""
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


def overshoot_certificate():
    depth=48
    P3=[3**i for i in range(depth+1)]
    cap=P3[-1].bit_length()-1
    cuts={F(2,3),F(1)}
    for i in range(1,depth+1):
        for d in range(i,P3[i].bit_length()):
            r=F(2**d,P3[i])
            if F(2,3)<=r<=1:
                cuts.add(r)
    maximum=0
    for r in cuts:
        row=[1]+[0]*cap
        debt=F(0)
        for i in range(1,depth+1):
            nxt=[0]*(cap+1)
            pref=0
            for d in range(1,cap+1):
                pref+=row[d-1]
                if not pref:
                    continue
                overshoot=r*F(P3[i],2**d)
                if overshoot>1:
                    debt+=pref*F(P3[i],4**d)*(F(3,2)-overshoot)
                else:
                    nxt[d]=pref
            row=nxt
        maximum=max(maximum,F(3,2)-debt)
    assert maximum<F(71,50)
    beta=F(7,2)*F(71,50)/3
    assert beta==F(497,300)
    return beta, len(cuts), maximum


def mgf_bound(t,beta):
    x=t/3
    exp_high=1+x+x*x/(2*(1-x/3))
    exp_low_negative=1-x+x*x/2-x**3/6
    u=1-F(7,2)*x
    den=u*exp_low_negative-F(1,4)+F(9,16)*x
    assert 0<x<=F(1,4) and u>0 and den>0
    a=max(1/u,F(3,4)/den)
    bounds=[a]
    if 1-beta*t>0:
        bounds.append(1/(1-beta*t))
    return exp_high*min(bounds)


def certificate():
    beta, cut_count, maximum=overshoot_certificate()
    Q,J,Kmax=2**60,640,128
    prob=[Q]*(Kmax+1)
    area=[100*Q]*(Kmax+1)
    for t0 in range(5,73):
        t=F(t0,100)
        exp_low=sum(t**i/z for i,z in enumerate((1,1,2,6,24,120,720,5040,40320)))
        fac=1/exp_low
        e=powers(fac.numerator,fac.denominator,Kmax,Q)
        z=mgf_bound(t,beta)
        for k,v in enumerate(e):
            p=z*v
            a=p*((2*k+F(1,3))/t+2/t**2)
            prob[k]=min(prob[k],-(-p.numerator//p.denominator))
            area[k]=min(area[k],-(-a.numerator//a.denominator))
    upper_w=[100*Q]*(Kmax+1)
    for a0 in range(4,72):
        a=F(a0,100)
        exp_low=sum(a**i/z for i,z in enumerate((1,1,2,6,24,120,720,5040,40320)))
        fac=1/exp_low
        e=powers(fac.numerator,fac.denominator,Kmax,Q)
        for t0 in range(max(a0+1,15),73):
            t=F(t0,100)
            dz=t-a
            z=(F(1,9)+1/(8*dz)+(F(3,4)/dz)**2)*mgf_bound(t,beta)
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
    assert (F(9,8)**3>F(4,3) and finite+F(9,8)*old_tail<F(971,5))
    assert F(9,2)*F(971,5)**3<2**25*F(9941,10000)**3
    assert (1+F(20,77))**3<2 and F(125993,100000)**3>2
    assert F(25+6-74,3)+62-F(34,3)-34==F(7,3)
    w=F(26,25)
    assert F(53,100)*4*F(125993,100000)*F(77,80)*F(9941,10000)*w+w**(-3)<F(3547,1000)
    mass=F(947473,10**18)
    mult=85*F(57,2)*F(1057,1024)*2**87*F(9,28)*mass**2/F(3547,1000)**2
    assert mult>8874 and 2*34+5+87==160
    return dict(overshoot_breakpoints=cut_count,overshoot_envelope=str(maximum),
                record_moment_beta=str(beta),finite_upper=str(finite),sum_upper="971/5",
                shell_charge="(9/2)*(971/5)^3",weak_K_upper="(3547/1000)*2^34",
                annular_coefficient=8874, log2_addend=160)


if __name__=="__main__":
    print(json.dumps(certificate(),indent=2))
