# -*- coding: utf-8 -*-
"""Bulk count-profile time series: mean offset + shape moments every position, n0..maxpos."""
import numpy as np, math, sys, time

ALPHA=math.log2(3.0)
mode=sys.argv[1]
if mode=='irr':
    maxpos=int(sys.argv[2]); n0=int(sys.argv[3]); outf=sys.argv[4]
    slope=1.0/ALPHA
else:
    P,Q=int(sys.argv[2]),int(sys.argv[3]); maxpos=int(sys.argv[4]); n0=int(sys.argv[5]); outf=sys.argv[6]
    slope=Q/P

W=int(maxpos*slope)+int(20*math.sqrt(maxpos))+128
c=np.zeros(W); c[0]=1.0
NS=maxpos-n0+1
ts=np.arange(n0,maxpos+1)
mo=np.zeros(NS); v2=np.zeros(NS); tail=np.zeros(NS); ent=np.zeros(NS)
kk=np.arange(160)
t0=time.time()
for pos in range(maxpos):
    npos=pos+1
    if mode=='irr':
        mwv=int(math.floor(npos/ALPHA))+1
    else:
        mwv=int(math.floor(npos*Q/P))+1
    bw=int(sys.argv[-1]) if sys.argv[-1].isdigit() and len(sys.argv)>5 else 256
    lo=max(0,mwv-2); hi=min(mwv+bw,W-2)
    seg=c[lo:hi+1]
    nc=np.zeros_like(seg)
    w=np.nonzero(seg)[0]
    if len(w):
        cw=seg[w]
        aw=w+lo
        ms=aw>=mwv
        np.add.at(nc,w[ms],cw[ms])
        mi=(aw+1>=mwv)
        ii=w[mi]+1
        ok=ii<len(nc)
        np.add.at(nc,ii[ok],cw[mi][ok])
    mx=nc.max()
    c[lo:hi+1]=nc/mx if mx>0 else nc
    if npos>=n0:
        prof=c[mwv:mwv+160]
        s=prof.sum()
        if s>0:
            prof=prof/s
            j=npos-n0
            mo[j]=(prof*kk).sum()
            v2[j]=(prof*(kk**2)).sum()
            tail[j]=prof[40:].sum()
            pp=prof[prof>0]
            ent[j]=-(pp*np.log(pp)).sum()
    if npos%100000==0:
        print(f'  pos {npos}/{maxpos} ({time.time()-t0:.0f}s)',flush=True)
np.savez(outf,ts=ts,mo=mo,v2=v2,tail=tail,ent=ent,mode=mode)
print(f'done in {time.time()-t0:.0f}s -> {outf}',flush=True)
