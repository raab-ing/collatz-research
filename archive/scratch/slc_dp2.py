"""Denser checkpoint DP for SL-C: store pinned rows at many m values."""
import numpy as np, math, sys, os, time
from numba import njit
RHO = math.log(2)/math.log(3)
SCR = os.path.dirname(os.path.abspath(__file__))
@njit(cache=True)
def minw_arr(nmax):
    mw=np.zeros(nmax+1,np.int64); w=0
    for t in range(1,nmax+1):
        thr=t*RHO
        while not (w>thr): w+=1
        mw[t]=w
    return mw
@njit(cache=True)
def dp_rows(nmax, checkpoints):
    mw=minw_arr(nmax); W=nmax+2
    d=np.zeros(W); d[0]=1.0; nd=np.zeros(W)
    nc=len(checkpoints)
    out_t=np.zeros(nc,np.int64); out_rows=np.zeros((nc,W))
    ci=0
    for t in range(1,nmax+1):
        mm=mw[t]
        for w in range(0,t+2): nd[w]=0.0
        lo=mw[t-1] if t-1>=1 else 0
        for w in range(lo,t):
            cw=d[w]
            if cw==0.0: continue
            if w>=mm: nd[w]+=cw*(1.0-RHO)
            if w+1>=mm and w+1<=t+1: nd[w+1]+=cw*RHO
        d,nd=nd,d
        if ci<nc and t==checkpoints[ci]:
            out_t[ci]=t; out_rows[ci]=d.copy(); ci+=1
    return out_t,out_rows
if __name__=='__main__':
    nmax=int(sys.argv[1]); 
    # checkpoints: dense from 800 to nmax
    chk=list(range(800,nmax+1,400))+[nmax]
    chk=sorted(set(c for c in chk if c<=nmax))
    t0=time.time()
    ts,rows=dp_rows(nmax,np.array(chk,np.int64))
    print('DP %.1fs, %d checkpoints, ts %d..%d'%(time.time()-t0,len(ts),ts[0],ts[-1]))
    np.savez(os.path.join(SCR,'slc_rows_dense.npz'),ts=ts,rows=rows)
