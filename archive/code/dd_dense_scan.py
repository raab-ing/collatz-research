"""Dense-readout DD scan: characteristic of boundary lanes at EVERY position.
Purpose: log-periodicity / renormalization test. Dense series Phi(n) for
irrational slope (mode irr) or rational P/Q, DD-compensated accumulation,
exact power-of-2 rescaling, high-precision precomputed w*alpha exponents.
Usage: python dd_dense_scan.py irr|P Q maxpos out.npz [noff]"""
import numpy as np, sys, time
from fractions import Fraction

def two_sum(a,b):
    s=a+b; bb=s-a; err=(a-(s-bb))+(b-bb); return s,err

mode=sys.argv[1]
if mode=='irr':
    P,Q=None,None; maxpos=int(sys.argv[2]); outf=sys.argv[3]
    noff=int(sys.argv[4]) if len(sys.argv)>4 else 12
else:
    P,Q=int(sys.argv[2]),int(sys.argv[3]); maxpos=int(sys.argv[4]); outf=sys.argv[5]
    noff=int(sys.argv[6]) if len(sys.argv)>6 else 12

ALPHA=1.58496250072115618145373894394781  # log2(3), 30 digits
# high-precision w*alpha table (irr) or w*P/Q exact (rat)
W=maxpos+16
warr=np.arange(W)
if mode=='irr':
    # better: integer-exact log2(3) approximation 2609199/1647093? no — use high-precision decimal
    from decimal import Decimal,getcontext
    getcontext().prec=50
    al=Decimal('1.5849625007211561814537389439478165087598144076924810604')
    walpha=np.array([float(Decimal(w)*al) for w in range(W)])
    # residual correction: Decimal product correctly rounded to double — error <= 0.5ulp of result
    # additionally store small residual for two-term subtraction accuracy
    walpha2=np.array([float((Decimal(w)*al)-Decimal(walpha[w])) for w in range(W)])
else:
    # rational slope: incr exponent = pos - w*P/Q exactly representable in rational; compute in doubles
    walpha=warr*(P/Q); walpha2=np.zeros(W)
print(f'dense DD scan mode={mode} maxpos={maxpos} noff={noff}',flush=True)

# pinning boundary: irrational critical line for irr, rational critical line for rat
import math
if mode=='irr':
    minw=np.array([math.floor(n/1.5849625007211562)+1 for n in range(maxpos+2)])
else:
    minw=np.array([math.floor(n*Q/P)+1 for n in range(maxpos+2)])

ln2=np.log(2.0); twopi=2.0*np.pi
ch=np.zeros(W);cl=np.zeros(W);rh=np.zeros(W);rl=np.zeros(W);ih=np.zeros(W);il=np.zeros(W)
ch[0]=1.0;rh[0]=1.0
t0=time.time()
# output arrays: per position, per offset: count share, cr, ci
out_cr=np.full((maxpos+1,noff),np.nan); out_ci=np.full((maxpos+1,noff),np.nan)
out_pb=np.zeros((maxpos+1,noff)); out_mw=np.zeros(maxpos+1,dtype=np.int64)
for pos in range(maxpos):
    npos=pos+1
    mwv=int(minw[npos])
    nch=np.zeros(W);ncl=np.zeros(W);nrh=np.zeros(W);nrl=np.zeros(W);nih=np.zeros(W);nil=np.zeros(W)
    act=(ch!=0)|(cl!=0)
    ms=act&(warr>=mwv)
    nch[ms]+=ch[ms];ncl[ms]+=cl[ms]
    nrh[ms]+=rh[ms];nrl[ms]+=rl[ms]
    nih[ms]+=ih[ms];nil[ms]+=il[ms]
    srcm=act&(warr+1>=mwv)
    srcw=warr[srcm]
    if len(srcw):
        if mode=='irr':
            ex=(pos-walpha[srcw])-walpha2[srcw]
        else:
            ex=(pos*Q-srcw*P)/Q
        incr=np.exp2(ex)
        angle=-twopi*incr/27.0
        ca=np.cos(angle);sa=np.sin(angle)
        fr=rh[srcw];fi=ih[srcw]
        nre_v=fr*ca-fi*sa; nim_v=fr*sa+fi*ca
        idx=srcw+1
        c1h,c1e=two_sum(nch[idx],ch[srcm])
        nch[idx]=c1h; ncl[idx]=ncl[idx]+c1e+cl[srcm]
        r1h,r1e=two_sum(nrh[idx],nre_v)
        nrh[idx]=r1h; nrl[idx]=nrl[idx]+r1e+rl[srcm]
        i1h,i1e=two_sum(nih[idx],nim_v)
        nih[idx]=i1h; nil[idx]=nil[idx]+i1e+il[srcm]
    mx=nch.max()
    if mx>1.0:
        e=int(np.floor(np.log2(mx)))+1
        fac=2.0**(-e)
        ch=nch*fac;cl=ncl*fac;rh=nrh*fac;rl=nrl*fac;ih=nih*fac;il=nil*fac
    else:
        ch=nch;cl=ncl;rh=nrh;rl=nrl;ih=nih;il=nil
    # dense readout: lanes mwv+off for off in range(noff)
    tot=ch.sum()+cl.sum()
    out_mw[npos]=mwv
    for off in range(noff):
        w0=mwv+off
        if w0<W and ch[w0]!=0:
            pb=ch[w0]/tot
            out_pb[npos,off]=pb
            out_cr[npos,off]=(rh[w0]+rl[w0])/ch[w0]
            out_ci[npos,off]=(ih[w0]+il[w0])/ch[w0]
    if npos%20000==0:
        print(f'  pos {npos}/{maxpos} ({time.time()-t0:.0f}s)',flush=True)
np.savez(outf,cr=out_cr,ci=out_ci,pb=out_pb,mw=out_mw,maxpos=maxpos,
         mode=mode,P=P if P else 0,Q=Q if Q else 0)
print(f'dense scan done in {time.time()-t0:.0f}s -> {outf}',flush=True)
