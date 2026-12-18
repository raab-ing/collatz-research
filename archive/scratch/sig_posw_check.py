"""Sliding-window replica of cst_memory_family_scan.cpp (pos,w) DP.
Determines whether scan's char=-0.396395 or sigma-chain's -0.396244 is correct
at k=301994,s=3 (L=301990,w0=190535).
"""
import math, sys
import numpy as np
from numba import njit

LN2=math.log(2.0); LN3=math.log(3.0); TWOPI=2*math.pi
ALPHA=math.log2(3.0); RHO=1.0/ALPHA

def minw_of(n):
    return int(math.floor(n/ALPHA))+1

@njit(cache=True)
def posw(Ltarget, w0target, W):
    """Track cnt,re,im over pos=0..Ltarget, weight in moving window
    [center-W/2, center+W/2] around center=round(pos*RHO). Arrays indexed by
    absolute w offset base. Returns cnt,re,im at (Ltarget,w0target).
    Window width W must exceed support."""
    maxw=w0target+W//2+10
    cnt=np.zeros(maxw+1); re=np.zeros(maxw+1); im=np.zeros(maxw+1)
    ncnt=np.zeros(maxw+1); nre=np.zeros(maxw+1); nim=np.zeros(maxw+1)
    cnt[0]=1.0; re[0]=1.0; im[0]=0.0
    half=W//2
    for pos in range(0,Ltarget):
        npos=pos+1
        # clear new arrays over reachable band only (full clear cheap enough? maxw~200k*300k too big)
        # instead clear only band that will be written
        c=int(round(npos*RHO))
        lo=max(0,c-half-2); hi=min(maxw,c+half+2)
        for w in range(lo,hi+1):
            ncnt[w]=0.0; nre[w]=0.0; nim[w]=0.0
        mw=int(npos/ALPHA)+1  # floor(npos/ALPHA)+1
        posln2=pos*LN2
        # source band at pos: center ~ pos*RHO
        c0=int(round(pos*RHO)); lo0=max(0,c0-half-2); hi0=min(maxw-1,c0+half+2)
        for w in range(lo0,hi0+1):
            cc=cnt[w]
            if cc==0.0: continue
            fr=re[w]; fi=im[w]
            if w>=mw:
                ncnt[w]+=cc; nre[w]+=fr; nim[w]+=fi
            nw=w+1
            if nw<=maxw and nw>=mw:
                inc=math.exp(posln2 - w*LN3)
                ang=-TWOPI*inc/27.0
                ca=math.cos(ang); sa=math.sin(ang)
                ncnt[nw]+=cc
                nre[nw]+=fr*ca-fi*sa
                nim[nw]+=fr*sa+fi*ca
        # normalize over band
        total=0.0
        for w in range(lo,hi+1): total+=ncnt[w]
        if total==0.0: return 0.0,0.0,0.0
        inv=1.0/total
        for w in range(lo,hi+1):
            cnt[w]=ncnt[w]*inv; re[w]=nre[w]*inv; im[w]=nim[w]*inv
        # zero the source band beyond new band to avoid stale (arrays reused)
        # swap not needed since we overwrite; but stale entries outside [lo,hi) in cnt remain
        # -> they were part of old band; new band shifted by <=1 so overlap is fine, but
        # entries in old band outside new band must be cleared:
        for w in range(max(0,c0-half-2), min(maxw+1,c0+half+3)):
            if w<lo or w>hi:
                cnt[w]=0.0; re[w]=0.0; im[w]=0.0
    # extract at (Ltarget, w0target): prob=cnt[w0], char=(re+i im)/cnt
    p=cnt[w0target]
    if p==0.0: return 0.0,0.0,0.0
    return p, re[w0target]/p, im[w0target]/p

if __name__=='__main__':
    Ltarget=301990; w0target=190535
    W=40000
    import time; t=time.time()
    p,cr,ci=posw(Ltarget,w0target,W)
    print(f'time {time.time()-t:.0f}s  prob={p:.6e}')
    print(f'char={cr:.6f}{ci:+.6f}j  |char|={math.hypot(cr,ci):.6f}')
    print('scan target: -0.396395-0.211609j  |.|=0.449341')
    print('sigma-chain: -0.396244-0.210987j')
