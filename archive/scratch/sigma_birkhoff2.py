import bisect, math
import numpy as np
from sigma_birkhoff import sigma_dp_series, fit_rate_c1

# For period-p word, check Z_m at ALL m (not just multiples) for oscillation,
# and extract B separately per residue class.
def series_all(gaps, mmax):
    p=len(gaps); f={0:1}; maxs=0; res={}
    for v in range(1,mmax+1):
        gv=gaps[(v-1)%p]
        items=sorted(f.items()); sig=[k for k,_ in items]; val=[x for _,x in items]
        suff=[0]*(len(sig)+1)
        for i in range(len(sig)-1,-1,-1): suff[i]=suff[i+1]+val[i]
        newmax=maxs+gv-1; fp={}
        for sp in range(0,newmax+1):
            idx=bisect.bisect_left(sig,sp-gv+1); s=suff[idx] if idx<len(suff) else 0
            if s: fp[sp]=s
        f=fp; maxs=newmax; res[v]=sum(f.values())
    return res

for name,g in [('alt12',[1,2]),('p3_121',[1,2,1]),('all2',[2])]:
    p=len(g); mmax=400
    res=series_all(g,mmax)
    ms=list(range(200,mmax+1)); Cs=[res[m] for m in ms]
    # fit with per-residue B: model logC = m lL -1.5logm + A + B_{m mod p}/m
    # build design: for each residue r, indicator
    X=[]; y=[]
    for m,c in zip(ms,Cs):
        row=[m,-1.5*math.log(m),1.0]
        for r in range(p): row.append((1.0/m) if (m%p)==r else 0.0)
        X.append(row); y.append(math.log(c))
    X=np.array(X); y=np.array(y)
    coef,_,_,_=np.linalg.lstsq(X,y,rcond=None)
    lL=coef[0]; Bs=coef[3:3+p]; A=coef[2]
    pred=X@coef; rms=np.sqrt(np.mean((y-pred)**2))
    print(f'{name}: Lambda={math.exp(lL):.5f} A={A:.3f} per-residue B={np.round(Bs,3)} rms={rms:.1e}')
    # also single-B fit for comparison
    L,B,r=fit_rate_c1(ms,Cs); print(f'    single-B fit: Lambda={L:.5f} B={B:.4f} rms={r:.1e}')
