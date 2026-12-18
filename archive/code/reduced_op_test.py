# -*- coding: utf-8 -*-
"""Reduced-operator validation — VECTORIZED. Lanes tracked only K+3 above boundary."""
import numpy as np, math, sys, time

ALPHA=math.log2(3.0)
TWPI=2*math.pi

def run_reduced(maxpos,K,mod27=27.0):
    W=int(maxpos/1.5)+64
    c=np.zeros(W); zr=np.zeros(W); zi=np.zeros(W)
    c[0]=1.0; zr[0]=1.0
    walpha=np.arange(W)*ALPHA
    out=np.full((maxpos+1,4),np.nan+0j)
    mwl=np.zeros(maxpos+1,dtype=int)
    nc=np.zeros(W); nr=np.zeros(W); ni=np.zeros(W)
    t0=time.time()
    for pos in range(maxpos):
        npos=pos+1
        mwv=int(math.floor(npos/ALPHA))+1
        lo=max(0,mwv-1); hi=min(mwv+K+1,W-2)
        idx=np.arange(lo,hi+1)
        nc[idx]=0; nr[idx]=0; ni[idx]=0
        act=c[idx]!=0
        if not act.any():
            c,zr,zi=nc,nr,ni; mwl[npos]=mwv; continue
        w=idx[act]
        cw=c[w]
        # stay branch: lanes w>=mwv survive
        ms=w>=mwv
        np.add.at(nc,w[ms],cw[ms])
        np.add.at(nr,w[ms],zr[w[ms]])
        np.add.at(ni,w[ms],zi[w[ms]])
        # increment branch: target within K lanes of boundary
        mi=(w+1>=mwv)&(w+1<=mwv+K)
        if mi.any():
            sw=w[mi]
            incr=np.exp2(pos-walpha[sw])
            ang=-TWPI*incr/mod27
            ca=np.cos(ang); sa=np.sin(ang)
            fr=zr[sw]; fi=zi[sw]
            np.add.at(nc,sw+1,c[w[mi]])
            np.add.at(nr,sw+1,fr*ca-fi*sa)
            np.add.at(ni,sw+1,fr*sa+fi*ca)
        # rescale to avoid overflow
        mx=nc[idx].max() if len(idx) else 0
        if mx>1.0:
            e=int(math.floor(math.log2(mx)))+1
            fac=2.0**(-e)
            c=nc*fac; zr=nr*fac; zi=ni*fac
        else:
            c,zr,zi=nc.copy(),nr.copy(),ni.copy()
        nc=np.zeros(W); nr=np.zeros(W); ni=np.zeros(W)
        mwl[npos]=mwv
        for off in range(4):
            w0=mwv+off
            if w0<W and c[w0]!=0:
                out[npos,off]=(zr[w0]+1j*zi[w0])/c[w0]
    return out,mwl

if __name__=='__main__':
    maxpos=int(sys.argv[1]) if len(sys.argv)>1 else 60000
    K=int(sys.argv[2]) if len(sys.argv)>2 else 24
    t0=time.time()
    out,mwl=run_reduced(maxpos,K)
    np.savez(f'data/reduced-K{K}-{maxpos//1000}k.npz',z=out,mw=mwl)
    print(f'reduced K={K} to {maxpos} in {time.time()-t0:.0f}s')
    d=np.load('data/cst-dense-irr-1M.npz')
    zt=d['cr'][:,0]+1j*d['ci'][:,0]
    for p in [5000,10000,30000,59000]:
        if p<=maxpos and not np.isnan(out[p,0].real):
            print(f'  pos {p}: lane0 diff vs trusted = {abs(out[p,0]-zt[p]):.3e}')
