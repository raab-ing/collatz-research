# -*- coding: utf-8 -*-
"""banded_raw.py — vectorized banded raw ensemble with rescaling — ground truth.
Keeps lanes [mw(n)-1, mw(n)+B-1]; rescales by powers of 2 to avoid overflow.
Records boundary z at events."""
import numpy as np

ALPHA=np.log2(3.0)
def run(npos,B=80,seed_correct=True):
    minw=np.floor(np.arange(npos+2)/ALPHA).astype(int)+1
    W=B+4
    # state arrays indexed by absolute lane — allocate enough: lanes up to max
    maxlane=int(npos/ALPHA)+B+10
    ch=np.zeros(maxlane);rh=np.zeros(maxlane);ih=np.zeros(maxlane)
    ch[0]=1.0;rh[0]=1.0
    out=[]
    warr=np.arange(maxlane)
    nch=np.zeros(maxlane);nrh=np.zeros(maxlane);nih=np.zeros(maxlane)
    for pos in range(npos):
        npos1=pos+1
        mwv=int(minw[npos1])
        hi=min(mwv+B,maxlane-1)
        lo=max(0,mwv-1)
        nch[lo:hi+2]=0;nrh[lo:hi+2]=0;nih[lo:hi+2]=0
        # active lanes in band
        idx=np.arange(lo,hi+1)
        w=warr[idx]
        cch=ch[idx]
        act=cch!=0
        ms=act&(w>=mwv)
        np.add.at(nch,idx[ms],cch[ms])
        np.add.at(nrh,idx[ms],rh[idx][ms])
        np.add.at(nih,idx[ms],ih[idx][ms])
        # increment branch
        srcm=act&(w+1>=mwv)&(w+1<=hi)
        sw=w[srcm]
        if len(sw):
            ex=(pos-ALPHA*sw)
            incr=np.exp2(ex)
            angle=-2*np.pi*incr/27.0
            ca=np.cos(angle);sa=np.sin(angle)
            fr=rh[idx][srcm];fi=ih[idx][srcm]
            nre=fr*ca-fi*sa;nim=fr*sa+fi*ca
            np.add.at(nch,sw+1,cch[srcm])
            np.add.at(nrh,sw+1,nre)
            np.add.at(nih,sw+1,nim)
        # rescale if large
        mx=nch[lo:hi+1].max()
        fac=1.0
        if mx>1e100:
            e=int(np.floor(np.log2(mx)))+1
            fac=2.0**(-e)
        ch=nch*fac;rh=nrh*fac;ih=nih*fac
        # record at events
        if mwv-int(minw[pos])==1 and ch[mwv]!=0:
            out.append((npos1,(npos1/ALPHA)%1.0,rh[mwv]/ch[mwv],nih[mwv]/ch[mwv]))
    return out

if __name__=='__main__':
    import time
    t0=time.time()
    rows=run(100000)
    print(f'100k positions in {time.time()-t0:.0f}s — {len(rows)} events')
    zs=np.array([complex(r[2],r[3]) for r in rows])
    n=len(zs)
    for w0 in range(5):
        seg=zs[w0*n//5:(w0+1)*n//5]
        print(f'  event window {w0}: Re mean {seg.real.mean():+.5f} imag mean {seg.imag.mean():+.5f}')
