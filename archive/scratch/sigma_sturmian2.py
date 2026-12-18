import bisect, math
import numpy as np
alpha=math.log2(3)
def sturmian_gaps(m):
    return [math.ceil(alpha*v)-math.ceil(alpha*(v-1)) for v in range(1,m+1)]

def dp_logseries(gaps,mmax):
    # float DP with rescaling; returns {m: logC(m)}
    f={0:1.0}; maxs=0; logscale=0.0; res={}
    SCALE=1e200
    for v in range(1,mmax+1):
        gv=gaps[v-1]
        items=sorted(f.items()); sig=[k for k,_ in items]; val=[x for _,x in items]
        suff=[0.0]*(len(sig)+1)
        for i in range(len(sig)-1,-1,-1): suff[i]=suff[i+1]+val[i]
        newmax=maxs+gv-1; fp={}
        for sp in range(0,newmax+1):
            idx=bisect.bisect_left(sig,sp-gv+1); s=suff[idx] if idx<len(suff) else 0.0
            if s>0: fp[sp]=s
        f=fp; maxs=newmax
        # rescale if needed
        mx=max(f.values()) if f else 0.0
        if mx>SCALE:
            for k in f: f[k]/=SCALE
            logscale+=math.log(SCALE)
        if v in res_check[0] or True:
            pass
        if v%1==0:
            res[v]=logscale+math.log(sum(f.values()))
    return res

res_check=[set(range(1,10))]
if __name__=='__main__':
    mmax=4000
    gaps=sturmian_gaps(mmax)
    print('gap freqs: g1=%.5f g2=%.5f'%(gaps.count(1)/mmax,gaps.count(2)/mmax))
    res=dp_logseries(gaps,mmax)
    ms=np.arange(1500,mmax+1); Cs=np.array([res[m] for m in ms])  # these are logC
    # fit logC = m lL -1.5 log m + A + B/m
    X=np.column_stack([ms,-1.5*np.log(ms),np.ones_like(ms),1.0/ms])
    coef,_,_,_=np.linalg.lstsq(X,Cs,rcond=None)
    lL,A,B=coef[0],coef[2],coef[3]
    pred=X@coef; resid=Cs-pred
    print(f'Lambda={math.exp(lL):.5f} A={A:.4f} B={B:.4f} rms={np.sqrt(np.mean(resid**2)):.2e}')
    r2=resid[-300:]
    print('resid last300: std=%.5f max=%.5f min=%.5f'%(r2.std(),r2.max(),r2.min()))
    # block means of resid to detect oscillation
    nb=10; blk=len(resid)//nb
    print('resid block means:',np.round([resid[i*blk:(i+1)*blk].mean() for i in range(nb)],4))
    np.savez('sturmian_zm.npz',ms=ms,logC=Cs,resid=resid)
