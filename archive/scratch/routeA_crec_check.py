"""Verify L c_{L,w} = sum_{k,b} binom(k,b) mu^{-k} c_{L-k,w-b}  (untwisted)."""
import math
from math import comb
RHO=math.log(2)/math.log(3)
H2=-(RHO*math.log2(RHO)+(1-RHO)*math.log2(1-RHO)); MU=2.0**H2
Lmax=40
C=[None]*(Lmax+1); C[0]={0:1.0}
invmu=1.0/MU
for L in range(1,Lmax+1):
    wmin=int(math.floor(L*RHO))+1
    cur={}
    for wp,cp in C[L-1].items():
        for wn in (wp,wp+1):
            if wn<wmin or wn>L: continue
            cur[wn]=cur.get(wn,0.0)+cp*invmu
    C[L]=cur
maxerr=0.0; worst=None
for L in range(2,Lmax+1):
    for w,clw in C[L].items():
        lhs=L*clw; rhs=0.0
        for k in range(1,L+1):
            bk0=math.ceil(k*RHO-1e-12)
            for b in range(bk0,k+1):
                wp=w-b
                if wp<0: continue
                if L-k==0:
                    if wp!=0: continue
                    cprev=1.0
                else:
                    cprev=C[L-k].get(wp,0.0)
                    if cprev==0.0: continue
                rhs+=comb(k,b)*(MU**-k)*cprev
        err=abs(lhs-rhs)
        if err>maxerr: maxerr=err; worst=(L,w,lhs,rhs)
print('untwisted c recurrence max err =',maxerr)
if worst: print('worst',worst)
