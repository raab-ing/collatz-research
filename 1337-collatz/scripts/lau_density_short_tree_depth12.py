#!/usr/bin/env python3
"""Check the protected short tree on the strict indexed unfiltered row."""
import json
from fractions import Fraction as F
from math import floor
from pathlib import Path


def replay():
    E,L=24,12
    modstep=4**E
    q=[9*4**(E-e) for e in range(1,E+1)]
    prev=[0,1,1]
    unit=1
    out=[]
    for d in range(1,L+1):
        size=3**(d+1)
        now=[0]*size
        unit*=modstep
        best=None
        for r in range(1,size):
            if r%3==0:
                continue
            weights=[q[e-1]*prev[a//3] for e in range(1,E+1)
                     if (a:=((r<<e)-1)%size)%9 in (3,6)]
            total=sum(weights)
            now[r]=unit+total
            key=total-max(weights),r
            if best is None or key<best:
                best=key
        prev=now
        if d>=9:
            out.append(dict(depth=d,r=best[1],g=str(F(best[0],unit))))
    g=F(best[0],unit)
    g_lo=F(floor(g*10**15),10**15)
    assert g>g_lo>F(2663046990501,10**15)
    lo,hi=79,80
    assert E<lo<hi<803718000004
    assert F(4,3)**2<2
    for c in (lo,hi):
        assert 6*(c-L-2)>c+1+(E+1)*L and 2*(c-L-2)>L+1
    H=E*L+hi
    assert H==368 and sum(F(16,3)**d for d in range(L+1))<2**39
    assert 2**145>2**41+2*L+160 and 2**145>H+39
    assert 3**13>H+40+18+7*13 and 3**32>4*32+320
    slack=[]
    for j,c,raw_c,lin,cost in [(1,170,F("169.81"),F("3.4881"),1),
                             (3,439,F("438.95"),F("10.46"),E+1)]:
        sub=(c-raw_c)*2**20-L*(4*j+raw_c+cost)
        linear=(lin-F(108*j,31)-F(1,10**12))*2**40-L*(4*j+F(1,10**12)+cost)
        assert sub>0 and linear>0
        slack.append([str(sub),str(linear)])
    p=Path(__file__).resolve().parents[1]/"results"/"lau-density-indexed-prefix-617121110.json"
    indexed=json.loads(p.read_text())
    row=indexed["rows"][0]
    assert row[0] is None and row[2]==2873144927500993326073 and F(row[4])==F(5723,10000)
    a32=sum(F(1,32**i) for i in range(32))
    beta=85*a32*2**87*F(9,28)*F(2867419999,10**25)**2*F(10**6,3665609)**2*F(row[4])
    u=floor(beta*(1+g_lo)*10**15)
    old=floor(beta*(1+F(2663046990501,10**15))*10**15)
    assert u>old==indexed["uniform_mul_10_15"]
    return dict(rows=out,directed_gain=str(g_lo),aux_height_exp=H,witnesses=[lo,hi],
                clock_slack=slack,beta=str(beta),uniform_15=u,old_tree_15=old)


if __name__=="__main__":
    print(json.dumps(replay(),indent=2))
