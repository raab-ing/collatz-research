# -*- coding: utf-8 -*-
"""Dense DD scan v2: active-band truncation + buffer reuse. Same DP semantics
as dd_dense_scan.py (validated), ~10x faster for long scans.
Usage: python dd_dense_scan2.py irr|P Q maxpos out.npz [noff]"""
import numpy as np, sys, time, math
from decimal import Decimal,getcontext

def two_sum(a,b):
    s=a+b; bb=s-a; err=(a-(s-bb))+(b-bb); return s,err

mode=sys.argv[1]
if mode=='irr':
    P,Q=None,None; maxpos=int(sys.argv[2]); outf=sys.argv[3]
    noff=int(sys.argv[4]) if len(sys.argv)>4 else 4
else:
    P,Q=int(sys.argv[2]),int(sys.argv[3]); maxpos=int(sys.argv[4]); outf=sys.argv[5]
    noff=int(sys.argv[6]) if len(sys.argv)>6 else 4

W=maxpos+16
warr=np.arange(W)
if mode=='irr':
    getcontext().prec=50
    al=Decimal('1.5849625007211561814537389439478165087598144076924810604')
    walpha=np.array([float(Decimal(w)*al) for w in range(W)])
    walpha2=np.array([float((Decimal(w)*al)-Decimal(walpha[w])) for w in range(W)])
    minw=np.array([math.floor(n/1.5849625007211562)+1 for n in range(maxpos+2)])
else:
    walpha=warr*(P/Q); walpha2=np.zeros(W)
    minw=np.array([math.floor(n*Q/P)+1 for n in range(maxpos+2)])
print(f'dense DD scan v2 mode={mode} maxpos={maxpos}',flush=True)

ln2=np.log(2.0); twopi=2.0*np.pi
# full-width state arrays but processed in bands
ch=np.zeros(W);cl=np.zeros(W);rh=np.zeros(W);rl=np.zeros(W);ih=np.zeros(W);il=np.zeros(W)
ch[0]=1.0;rh[0]=1.0
# reusable buffers
nch=np.zeros(W);ncl=np.zeros(W);nrh=np.zeros(W);nrl=np.zeros(W);nih=np.zeros(W);nil=np.zeros(W)
t0=time.time()
out_cr=np.full((maxpos+1,noff),np.nan); out_ci=np.full((maxpos+1,noff),np.nan)
out_pb=np.zeros((maxpos+1,noff)); out_mw=np.zeros(maxpos+1,dtype=np.int64)
for pos in range(maxpos):
    npos=pos+1
    mwv=int(minw[npos])
    # active band: lanes [lo, hi] - below lo all zero, above hi all zero
    lo=max(0,mwv-1); hi=min(pos+2,W-1)
    sl=slice(lo,hi+1)
    w=warr[sl]
    nch[sl]=0;ncl[sl]=0;nrh[sl]=0;nrl[sl]=0;nih[sl]=0;nil[sl]=0
    cch=ch[sl];ccl=cl[sl];crh=rh[sl];crl=rl[sl];cih=ih[sl];cil=il[sl]
    act=(cch!=0)|(ccl!=0)
    ms=act&(w>=mwv)
    nch[sl][ms]+=cch[ms];ncl[sl][ms]+=ccl[ms]
    nrh[sl][ms]+=crh[ms];nrl[sl][ms]+=crl[ms]
    nih[sl][ms]+=cih[ms];nil[sl][ms]+=cil[ms]
    srcm=act&(w+1>=mwv)
    sw=w[srcm]
    if len(sw):
        if mode=='irr':
            ex=(pos-walpha[sw])-walpha2[sw]
        else:
            ex=(pos*Q-sw*P)/Q
        incr=np.exp2(ex)
        angle=-twopi*incr/27.0
        ca=np.cos(angle);sa=np.sin(angle)
        fr=crh[srcm];fi=cih[srcm]
        nre_v=fr*ca-fi*sa; nim_v=fr*sa+fi*ca
        idx=sw+1
        c1h,c1e=two_sum(nch[idx],cch[srcm])
        nch[idx]=c1h; ncl[idx]=ncl[idx]+c1e+ccl[srcm]
        r1h,r1e=two_sum(nrh[idx],nre_v)
        nrh[idx]=r1h; nrl[idx]=nrl[idx]+r1e+crl[srcm]
        i1h,i1e=two_sum(nih[idx],nim_v)
        nih[idx]=i1h; nil[idx]=nil[idx]+i1e+cil[srcm]
    # rescale - check band max
    mx=nch[sl].max() if hi>lo else 0.0
    if mx>1.0:
        e=int(np.floor(np.log2(mx)))+1
        fac=2.0**(-e)
        ch[sl]=nch[sl]*fac;cl[sl]=ncl[sl]*fac;rh[sl]=nrh[sl]*fac;rl[sl]=nrl[sl]*fac;ih[sl]=nih[sl]*fac;il[sl]=nil[sl]*fac
    else:
        ch[sl]=nch[sl];cl[sl]=ncl[sl];rh[sl]=nrh[sl];rl[sl]=nrl[sl];ih[sl]=nih[sl];il[sl]=nil[sl]
    tot=ch[sl].sum()+cl[sl].sum()
    out_mw[npos]=mwv
    for off in range(noff):
        w0=mwv+off
        if w0<W and ch[w0]!=0:
            out_pb[npos,off]=ch[w0]/tot
            out_cr[npos,off]=(rh[w0]+rl[w0])/ch[w0]
            out_ci[npos,off]=(ih[w0]+il[w0])/ch[w0]
    if npos%10000==0:
        print(f'  pos {npos}/{maxpos} ({time.time()-t0:.0f}s)',flush=True)
np.savez(outf,cr=out_cr,ci=out_ci,pb=out_pb,mw=out_mw,maxpos=maxpos,mode=mode,P=P or 0,Q=Q or 0)
print(f'done in {time.time()-t0:.0f}s -> {outf}',flush=True)
