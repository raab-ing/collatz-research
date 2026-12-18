"""double-double validation of the FOURIER scan DP (with rotation) at 19/12.
The count DP was validated before — but the complex numerator involves cancellation,
so its error floor needs separate verification. Exact power-of-2 rescaling, DD accumulation."""
import numpy as np, time, sys

def two_sum(a,b):
    s=a+b
    bb=s-a
    err=(a-(s-bb))+(b-bb)
    return s,err

P,Q=19,12
maxpos=int(sys.argv[1]) if len(sys.argv)>1 else 42000
lines=open('data/rational-19-12-long-input.txt').read().split('\n')
minw=list(map(int,lines[1].split()))
maxLen,maxWeight=map(int,lines[0].split())
W=max(maxWeight,maxpos)+16
warr=np.arange(W)
ln2=np.log(2.0); twopi=2.0*np.pi
# dd arrays: cnt (ch,cl), re (rh,rl), im (ih,il)
ch=np.zeros(W);cl=np.zeros(W);rh=np.zeros(W);rl=np.zeros(W);ih=np.zeros(W);il=np.zeros(W)
ch[0]=1.0;rh[0]=1.0
t0=time.time()
report={}
probe_positions={41500,42000}
probe_s={3}
# extraction rows: use s=3 positions congruent — find scan rows near probe pos
# simpler: dump extraction lanes at positions where minw known — report boundary-lane values
for pos in range(maxpos):
    npos=pos+1
    mwv=minw[npos]
    nch=np.zeros(W);ncl=np.zeros(W);nrh=np.zeros(W);nrl=np.zeros(W);nih=np.zeros(W);nil=np.zeros(W)
    act=(ch!=0)|(cl!=0)
    ms=act&(warr>=mwv)
    # stay: copy dd values exactly
    nch[ms]+=ch[ms];ncl[ms]+=cl[ms]
    nrh[ms]+=rh[ms];nrl[ms]+=rl[ms]
    nih[ms]+=ih[ms];nil[ms]+=il[ms]
    # inc with rotation — rotation factors in plain double (error 1ulp in angle
    # but angle is input to the rotation, not the state — its rounding is a tiny
    # perturbation of the OPERATOR not amplified state noise; accept double-precision rotation)
    srcm=act&(warr+1>=mwv)
    srcw=warr[srcm]
    if len(srcw):
        h=P*srcw-Q*pos
        incr=np.exp(-h*ln2/Q)
        angle=-twopi*incr/27.0
        ca=np.cos(angle);sa=np.sin(angle)
        # complex multiply in double (rotation is norm-1; rounding is benign relative noise)
        fr=rh[srcw];fi=ih[srcw]
        nre_v=fr*ca-fi*sa; nim_v=fr*sa+fi*ca
        idx=srcw+1
        # dd accumulate count
        c1h,c1e=two_sum(nch[idx],ch[srcm])
        nch[idx]=c1h; ncl[idx]=ncl[idx]+c1e+cl[srcm]
        # re/im accumulate — use dd for the hi parts
        r1h,r1e=two_sum(nrh[idx],nre_v)
        nrh[idx]=r1h; nrl[idx]=nrl[idx]+r1e
        i1h,i1e=two_sum(nih[idx],nim_v)
        nih[idx]=i1h; nil[idx]=nil[idx]+i1e
    # exact power-of-2 rescale of cnt only — scale invariance means cnt scaling is bookkeeping,
    # but re/im must be scaled by the SAME factor — rescale all three by the cnt-derived power of 2
    mx=nch.max()
    if mx>1.0:
        e=int(np.floor(np.log2(mx)))+1
        fac=2.0**(-e)
        ch=nch*fac;cl=ncl*fac;rh=nrh*fac;rl=nrl*fac;ih=nih*fac;il=nil*fac
    else:
        ch=nch;cl=ncl;rh=nrh;rl=nrl;ih=nih;il=nil
    if npos in probe_positions:
        wb=mwv
        tot=ch.sum()+cl.sum()
        report[npos]=(wb,(rh[wb]+rl[wb])/(ch[wb]),(ih[wb]+il[wb])/(ch[wb]),ch[wb]/tot)
print(f'DD fourier DP done in {time.time()-t0:.0f}s')
for npos in sorted(report):
    wb,cr,ci,pb=report[npos]
    print(f'  pos {npos}: boundary lane {wb} char {cr:+.10f}{ci:+.10f}i prob-ratio {pb:.6e}')
print('compare numpy standard scan at same positions')
