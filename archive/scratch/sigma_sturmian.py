"""Compute Z_m for the ACTUAL alpha-Sturmian gap word (aperiodic) and test
whether O(1/m) coefficient is clean (ergodic avg) vs oscillating."""
import bisect, math
import numpy as np
alpha=math.log2(3)
def sturmian_gaps(m):
    # g_v = ceil(alpha*v)-ceil(alpha*(v-1)) for v=1..m  -> in {1,2}
    return [math.ceil(alpha*v)-math.ceil(alpha*(v-1)) for v in range(1,m+1)]

def dp_series(gaps,mmax):
    # gaps indexed 0.. ; step v uses gaps[v-1]
    f={0:1}; maxs=0; res={}
    for v in range(1,mmax+1):
        gv=gaps[v-1]
        items=sorted(f.items()); sig=[k for k,_ in items]; val=[x for _,x in items]
        suff=[0]*(len(sig)+1)
        for i in range(len(sig)-1,-1,-1): suff[i]=suff[i+1]+val[i]
        newmax=maxs+gv-1; fp={}
        for sp in range(0,newmax+1):
            idx=bisect.bisect_left(sig,sp-gv+1); s=suff[idx] if idx<len(suff) else 0
            if s: fp[sp]=s
        f=fp; maxs=newmax; res[v]=sum(f.values())
    return res

if __name__=='__main__':
    mmax=1500
    gaps=sturmian_gaps(mmax)
    print('gap freqs: g1=',gaps.count(1)/mmax,' g2=',gaps.count(2)/mmax)
    res=dp_series(gaps,mmax)
    # check oscillation: look at Z_m / (Lambda^m m^-1.5) detrended
    ms=np.arange(200,mmax+1); Cs=np.array([res[m] for m in ms],float)
    # fit single model
    X=np.column_stack([ms,-1.5*np.log(ms),np.ones_like(ms),1.0/ms])
    y=np.log(Cs); coef,_,_,_=np.linalg.lstsq(X,y,rcond=None)
    lL,A,B=coef[0],coef[2],coef[3]
    pred=X@coef; resid=y-pred
    print(f'Lambda={math.exp(lL):.5f} A={A:.4f} B={B:.4f} rms={np.sqrt(np.mean(resid**2)):.2e}')
    # residual oscillation amplitude vs m (last 200)
    r2=resid[-200:]
    print('resid last200: std=%.4f max=%.4f min=%.4f'%(r2.std(),r2.max(),r2.min()))
    # detrended Z ratio oscillation: print Z_m*Lambda^-m*m^1.5 sampled
    Lam=math.exp(lL)
    ratio=Cs/(Lam**ms*ms**-1.5)
    print('ratio samples (every 50):',np.round(ratio[::50],4))
    print('ratio last 10:',np.round(ratio[-10:],4))
    np.savez('sturmian_zm.npz',ms=ms,Cs=Cs,resid=resid)
