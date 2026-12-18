# -*- coding: utf-8 -*-
"""Bulk count-profile scan: comoving-frame count distribution near the boundary.
Counts only (rotation-independent) — cheap. Saves normalized profiles at checkpoints.
Usage: python bulk_profile_scan.py irr|P Q maxpos out.npz"""
import numpy as np, math, sys, time

ALPHA=math.log2(3.0)
mode=sys.argv[1]
if mode=='irr':
    maxpos=int(sys.argv[2]); outf=sys.argv[3]
    slope=1.0/ALPHA
else:
    P,Q=int(sys.argv[2]),int(sys.argv[3]); maxpos=int(sys.argv[4]); outf=sys.argv[5]
    slope=Q/P

W=int(maxpos*slope)+int(20*math.sqrt(maxpos))+64
c=np.zeros(W)
c[0]=1.0
warr=np.arange(W)
NPROF=320  # offsets to save
checkpoints=sorted(set([int(x) for x in np.geomspace(1000,maxpos,40)]))
profs=np.full((len(checkpoints),NPROF),np.nan)
mws=np.zeros(len(checkpoints),dtype=int)
tots=np.zeros(len(checkpoints))
t0=time.time()
ci=0
for pos in range(maxpos):
    npos=pos+1
    if mode=='irr':
        mwv=int(math.floor(npos/ALPHA))+1
    else:
        mwv=int(math.floor(npos*Q/P))+1
    # band around boundary: diffusion width ~ 4*sqrt(pos) safety
    bw=int(6*math.sqrt(pos+1))+24
    lo=max(0,mwv-2); hi=min(mwv+bw,W-2)
    seg=c[lo:hi+1]
    nc=np.zeros_like(seg)
    w=np.nonzero(seg)[0]
    if len(w):
        cw=seg[w]
        aw=w+lo  # absolute lane; lo is nondecreasing so lanes below band stay zero and unread
        ms=aw>=mwv
        np.add.at(nc,w[ms],cw[ms])  # stay
        mi=(aw+1>=mwv)
        ii=w[mi]+1
        ok=ii<len(nc)
        np.add.at(nc,ii[ok],cw[mi][ok])  # increment; drops only beyond 6*sqrt(n) above boundary
    mx=nc.max()
    c[lo:hi+1]=nc/mx if mx>0 else nc
    if (npos==checkpoints[ci]) if ci<len(checkpoints) else False:
        tot=c[lo:hi+1].sum()
        tots[ci]=tot
        mws[ci]=mwv
        for k in range(NPROF):
            w0=mwv+k
            if w0<W:
                profs[ci,k]=c[w0]
        ci+=1
    if npos%200000==0:
        print(f'  pos {npos}/{maxpos} ({time.time()-t0:.0f}s)',flush=True)
np.savez(outf,profs=profs,mws=mws,tots=tots,checkpoints=np.array(checkpoints),mode=mode)
print(f'done in {time.time()-t0:.0f}s -> {outf}',flush=True)
