"""Pinned counts at large records via float DP normalized by mu^L.
Rational boundary (k,d): survive w_t*k > t*d.  y = C*L^1.5/mu^L ~ G(x_s).
Check convergence across records k=149..5755 for fixed s.
"""
import math, json
import numpy as np

rho=math.log(2)/math.log(3); alpha=math.log2(3.0)
H2=-rho*math.log2(rho)-(1-rho)*math.log2(1-rho); mu=2.0**H2
invm=1.0/mu
recs=[tuple(r) for r in json.load(open('scratch/gf_route/records.json'))]

def run_record(k,d,slist):
    """DP to L=k-1-smin; return {s: y} for requested s."""
    smin=min(slist); Lmax=k-1-smin
    dp={0:1.0}
    out={}
    need={k-1-s for s in slist}
    for t in range(1,Lmax+1):
        mw=(t*d)//k+1
        nd={}
        for w,c in dp.items():
            if w>=mw: nd[w]=nd.get(w,0.0)+c
            nw=w+1
            if nw>=mw: nd[nw]=nd.get(nw,0.0)+c
        for w in nd: nd[w]*=invm
        dp=nd
        if t in need:
            s=k-1-t; w0=d-2
            c=dp.get(w0,0.0)
            out[s]=c*(t**1.5) if c>0 else 0.0
    return out

slist=[3,4,5,6,8,10,12,15,20]
print('record        ' + '  '.join(f's={s:<8}' for s in slist))
for (k,d) in recs:
    if k<100: continue
    if k>6000: break
    out=run_record(k,d,slist)
    print(f'k={k:<6} d={d:<6} ' + '  '.join(f'{out.get(s,0):8.4f}' for s in slist))
