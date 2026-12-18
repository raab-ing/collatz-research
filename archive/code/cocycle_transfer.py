# -*- coding: utf-8 -*-
"""cocycle_transfer.py — test CF-transfer: does the cocycle observable z_n
converge at the same (polynomial) rate for irrational alpha=log2(3) as for
rational convergents p/q -> alpha?  If yes, the irrational saturation lemma
inherits the rational rate."""
import numpy as np, math, sys

def make(ALPHA):
    NU=1-1/ALPHA; TW=-2*np.pi/27
    def twist(theta,k,delta):
        return np.exp(1j*TW*(2.0**(-ALPHA*(1-theta)))*(3.0**(-(k+delta-1))))
    def micro(C,Mc,theta,delta,K):
        ks=np.arange(K+1)+delta; up=ks<=K; dn=(ks-1>=0)&(ks-1<=K)
        Cn=np.zeros_like(C); Mn=np.zeros_like(Mc)
        Cn[up]+=C[ks[up]]; Cn[dn]+=C[ks[dn]-1]
        Mn[up]+=Mc[ks[up]]
        kk=np.arange(K+1); A=-(2*np.pi/27)*(2.0**(-ALPHA*(1-theta)))*np.power(3.0,-(kk+delta-1))
        R=np.exp(1j*A); Mn[dn]+=R[dn]*Mc[ks[dn]-1]
        return Cn,Mn
    def evstep(C,Mc,theta_event,gap,K):
        for j in range(1,gap):
            th=(theta_event-(gap-j+1)/ALPHA)%1.0
            C,Mc=micro(C,Mc,th,0,K)
        ths=(theta_event-1/ALPHA)%1.0
        C,Mc=micro(C,Mc,ths,1,K)
        return C,Mc
    def gapof(te): return 1 if te<(2/ALPHA-1) else 2
    return twist,micro,evstep,gapof

def simulate(ALPHA,nevents,K=25):
    twist,micro,evstep,gapof=make(ALPHA)
    th=(1/ALPHA)*0.5; x=ALPHA*th
    C=np.zeros(K+1); Mc=np.zeros(K+1,dtype=complex); C[0]=1.0; Mc[0]=1.0
    xs=[];zs=[]
    for ev in range(nevents):
        x=(x+(2-ALPHA))%1.0; th=x/ALPHA
        g=gapof(th)
        C,Mc=evstep(C,Mc,th,g,K)
        sc=C[0] if C[0]!=0 else C.sum(); C=C/sc; Mc=Mc/sc
        xs.append(x); zs.append(Mc[0]/C[0])
    return np.array(xs),np.array(zs)

def residual_decay(xs,zs,bins=40):
    """measure |z_n - section(theta_n)|: bin by phase x, take late-M per bin as
    section ref, residual = deviation. Return (bin centers, mean |resid|)."""
    n=len(zs); nb=bins
    edges=np.linspace(0,1,nb+1); idx=np.digitize(xs,edges)-1
    # use last 30% as reference section
    cut=int(0.7*n); ref={}
    for b in range(nb):
        m=(idx==b)&(np.arange(n)>=cut)
        ref[b]=np.nanmean(zs[m]) if m.sum()>3 else np.nan
    res=np.full(n,np.nan)
    for i in range(n):
        r=ref.get(idx[i],np.nan)
        if not np.isnan(r): res[i]=abs(zs[i]-r)
    # median |resid| in early vs late thirds
    thirds=[res[:n//3],res[n//3:2*n//3],res[2*n//3:]]
    return [np.nanmedian(t) for t in thirds if np.isfinite(t).sum()>10]

if __name__=='__main__':
    al=float(sys.argv[1]) if len(sys.argv)>1 else math.log2(3)
    nev=int(sys.argv[2]) if len(sys.argv)>2 else 60000
    xs,zs=simulate(al,nev)
    med=residual_decay(xs,zs)
    print('alpha=%.6f nev=%d  resid medians (early/mid/late):'%(al,nev),['%.2e'%m for m in med])
    # crude rate: fit log(resid)~ -p log(n) on late half binned
    n=len(zs); idx=np.digitize(xs,np.linspace(0,1,41))-1
    cut=int(0.7*n); ref={b:np.nanmean(zs[(idx==b)&(np.arange(n)>=cut)]) for b in range(40)}
    rr=np.array([abs(zs[i]-ref[idx[i]]) if idx[i] in ref and not np.isnan(ref[idx[i]]) else np.nan for i in range(n)])
    # bin residuals by n-decade, take median
    edges_n=np.logspace(np.log10(200),np.log10(n),12).astype(int)
    cents=[]; meds=[]
    for a,b in zip(edges_n[:-1],edges_n[1:]):
        seg=rr[a:b]; seg=seg[np.isfinite(seg)]
        if len(seg)>20: cents.append(np.sqrt(a*b)); meds.append(np.median(seg))
    cents=np.array(cents); meds=np.array(meds)
    ok=meds>0
    if ok.sum()>3:
        sl=np.polyfit(np.log(cents[ok]),np.log(meds[ok]),1)
        print('  resid~n^%.3f  (p=%.3f)'%(sl[0],-sl[0]))
