#!/usr/bin/env python3
"""Exact entrance-band inverse charge and finite ladder splice."""
import json
from fractions import Fraction as F

def inverse_window(depth,a,b):
    P3=[3**i for i in range(depth+1)]
    cap=P3[-1].bit_length()-1
    cuts={a,b}
    for i in range(1,depth+1):
        for j in range(i,P3[i].bit_length()):
            r=F(2**j,P3[i])
            if a<=r<=b:
                cuts.add(r)
    worst=F(0)
    arg=None
    for r in sorted(cuts):
        rn,rd=r.numerator,r.denominator
        for right in (False,True):
            if right and r==b:
                continue
            row=[1]+[0]*cap
            prob=inv=0
            for u in P3[1:]:
                nxt=[0]*(cap+1)
                pref=0
                left=rn*u
                for j in range(1,cap+1):
                    pref+=row[j-1]
                    if not pref:
                        continue
                    rhs=rd<<j
                    if left>rhs or (right and left==rhs):
                        prob+=(pref*u)<<(2*(cap-j))
                        inv+=pref<<(cap-j)
                    else:
                        nxt[j]=pref
                row=nxt
            val=1-F(prob,4**cap)+F(inv,2**cap)/r
            if val>worst:
                worst,arg=val,(r,right)
    return worst,len(cuts),arg

def certificate():
    Bstar=8000
    lo,hi=F(1,Bstar),F(3,2*Bstar)
    inv,cuts,arg=inverse_window(192,lo,hi)
    eta=F(16851,20000)
    assert cuts==102 and inv<eta
    assert arg==(F(8796093022208,50031545098999707),True)
    z=F(678861,10**6)
    L=F(19237,5000)
    A=L*z*2**8
    c=F(125992105,10**8)
    w=F(92263,100000)
    K=F(107277,25000)
    assert (1+1/L)**3<2 and c**3>2
    assert A>50 and Bstar==20**3
    a=F(53,100)*8*c*(L/4)*z
    assert a*w+eta*w**(-3)<K
    assert F(951,1000)*a*w+F(481,500)*w**(-3)<K
    assert K*w**3>1
    mass=F(316734,10**20)
    assert 85*F(339,10)*F(1057,1024)*2**87*F(9,28)*mass**2/K**2>F(403,5000)
    assert 2*33+5+87==158
    return dict(depth=192, Bstar=Bstar, entrance_lo=str(lo), entrance_hi=str(hi),
                phase_breakpoints=cuts, worst_phase=str(arg[0]), worst_side="right",
                inverse_overshoot_large_cap_upper=str(eta), middle_cap_ladder_ratio="951/1000",
                weak_K_upper="(107277/25000)*2^33", annular_coefficient="403/5000",
                log2_addend=158)

if __name__=="__main__":
    print(json.dumps(certificate(),indent=2))
