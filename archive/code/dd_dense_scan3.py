# -*- coding: utf-8 -*-
"""Banded dense DD scan v3 — exploit monotone weight: boundary lanes depend only
on nearby lanes. Fixed band width B following the boundary => cost LINEAR in length.
Same DP semantics as v2 (validated). Usage: python dd_dense_scan3.py irr|P Q maxpos out.npz [noff] [band]"""
import numpy as np, sys, time, math
from decimal import Decimal,getcontext

def two_sum(a,b):
    s=a+b; bb=s-a; err=(a-(s-bb))+(b-bb); return s,err

mode=sys.argv[1]
if mode=='irr':
    P,Q=None,None; maxpos=int(sys.argv[2]); outf=sys.argv[3]
    noff=int(sys.argv[4]) if len(sys.argv)>4 else 4
    band=int(sys.argv[5]) if len(sys.argv)>5 else 0
else:
    P,Q=int(sys.argv[2]),int(sys.argv[3]); maxpos=int(sys.argv[4]); outf=sys.argv[5]
    noff=int(sys.argv[6]) if len(sys.argv)>6 else 4
    band=int(sys.argv[7]) if len(sys.argv)>7 else 0

W=maxpos+16
if mode=='irr':
    getcontext().prec=50
    al=Decimal('1.5849625007211561814537389439478165087598144076924810604')
    # compute walpha lazily per-lane to avoid huge arrays — precompute over needed range only
    walpha_arr=np.array([float(Decimal(w)*al) for w in range(W)])
    walpha2_arr=np.array([float((Decimal(w)*al)-Decimal(walpha_arr[w])) for w in range(W)])
    minw=np.array([math.floor(n/1.5849625007211562)+1 for n in range(maxpos+2)])
else:
    walpha_arr=None; walpha2_arr=None
    minw=np.array([math.floor(n*Q/P)+1 for n in range(maxpos+2)])
print(f'banded DD scan v3 mode={mode} maxpos={maxpos} band={band}',flush=True)

ln2=np.log(2.0); twopi=2.0*np.pi
# state arrays only over the band window — store at absolute indices but allocate full width?
# simpler: allocate full width but only ever touch band — memory is cheap, time is what matters.
# actually allocate only band+2 using offset indexing: lane index l maps to l - base
ch=np.zeros(W);cl=np.zeros(W);rh=np.zeros(W);rl=np.zeros(W);ih=np.zeros(W);il=np.zeros(W)
ch[0]=1.0;rh[0]=1.0
nch=np.zeros(W);ncl=np.zeros(W);nrh=np.zeros(W);nrl=np.zeros(W);nih=np.zeros(W);nil=np.zeros(W)
warr=np.arange(W)
t0=time.time()
out_cr=np.full((maxpos+1,noff),np.nan); out_ci=np.full((maxpos+1,noff),np.nan)
out_mw=np.zeros(maxpos+1,dtype=np.int64)
zero_thresh=0.0
for pos in range(maxpos):
    npos=pos+1
    mwv=int(minw[npos])
    # band: lanes [mwv-1, mwv+band-1] absolute — everything else treated as zero
    bb=band if band>0 else int(8.0*math.sqrt(pos+1))+16
    lo=max(0,mwv-1); hi=min(mwv+bb-1,W-1)
    idx=np.arange(lo,hi+1)
    w=warr[idx]
    nch[idx]=0;ncl[idx]=0;nrh[idx]=0;nrl[idx]=0;nih[idx]=0;nil[idx]=0
    cch=ch[idx];ccl=cl[idx];crh=rh[idx];crl=rl[idx];cih=ih[idx];cil=il[idx]
    act=(cch!=0)|(ccl!=0)
    ms=act&(w>=mwv)
    np.add.at(nch,idx[ms],cch[ms]); np.add.at(ncl,idx[ms],ccl[ms])
    np.add.at(nrh,idx[ms],crh[ms]); np.add.at(nrl,idx[ms],crl[ms])
    np.add.at(nih,idx[ms],cih[ms]); np.add.at(nil,idx[ms],cil[ms])
    # increment branch: lane w feeds lane w+1 — only keep targets inside band
    srcm=act&(w+1>=mwv)&(w+1<=hi)
    sw=w[srcm]
    if len(sw):
        if mode=='irr':
            ex=(pos-walpha_arr[sw])-walpha2_arr[sw]
        else:
            ex=(pos*Q-sw*P)/Q
        incr=np.exp2(ex)
        angle=-twopi*incr/27.0
        ca=np.cos(angle);sa=np.sin(angle)
        fr=crh[srcm];fi=cih[srcm]
        nre_v=fr*ca-fi*sa; nim_v=fr*sa+fi*ca
        tgt=sw+1
        c1h,c1e=two_sum(nch[tgt],cch[srcm])
        nch[tgt]=c1h; ncl[tgt]=ncl[tgt]+c1e+ccl[srcm]
        r1h,r1e=two_sum(nrh[tgt],nre_v)
        nrh[tgt]=r1h; nrl[tgt]=nrl[tgt]+r1e+crl[srcm]
        i1h,i1e=two_sum(nih[tgt],nim_v)
        nih[tgt]=i1h; nil[tgt]=nil[tgt]+i1e+cil[srcm]
    mx=nch[idx].max() if len(idx) else 0.0
    if mx>1.0:
        e=int(np.floor(np.log2(mx)))+1
        fac=2.0**(-e)
        ch[idx]=nch[idx]*fac;cl[idx]=ncl[idx]*fac;rh[idx]=nrh[idx]*fac;rl[idx]=nrl[idx]*fac;ih[idx]=nih[idx]*fac;il[idx]=nil[idx]*fac
    else:
        ch[idx]=nch[idx];cl[idx]=ncl[idx];rh[idx]=nrh[idx];rl[idx]=nrl[idx];ih[idx]=nih[idx];il[idx]=nil[idx]
    out_mw[npos]=mwv
    for off in range(noff):
        w0=mwv+off
        if w0<=hi and ch[w0]!=0:
            out_cr[npos,off]=(rh[w0]+rl[w0])/ch[w0]
            out_ci[npos,off]=(ih[w0]+il[w0])/ch[w0]
    if npos%100000==0:
        print(f'  pos {npos}/{maxpos} ({time.time()-t0:.0f}s)',flush=True)
np.savez(outf,cr=out_cr,ci=out_ci,mw=out_mw,maxpos=maxpos,mode=mode,P=P or 0,Q=Q or 0,band=band)
print(f'done in {time.time()-t0:.0f}s -> {outf}',flush=True)
