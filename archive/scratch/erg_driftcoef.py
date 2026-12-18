"""erg_driftcoef.py — extract per-residue 1/v drift coefficients of mu_v for periodic words,
and check whether the circle-average of c/h equals -3/2 (the -3/2 mechanism).
For period-p word: logC drift coeff = (1/p) sum_r c_r/h_r  should = -3/2.
"""
import math
import numpy as np
from erg_mu import dp_mu

def analyze(name, g, mmax=200000):
    H=int(4.0*math.sqrt(mmax*math.log(mmax))+200)
    lc,muv,_=dp_mu(mmax,g,H)  # muv indexed by v? check: dp_mu returns mu array
    # muv[v] = mu at step v; use v in [mmax/2, mmax] for asymptotic fit
    p=len(set(g[:20].tolist()))  # period guess
    # determine period from g pattern (assume g periodic with period = len of repeating unit passed)
    # caller passes g as one period tiled; recover period by finding smallest p with g[i]==g[i%p]
    gg=g[:mmax-1]
    per=1
    for cand in range(1,200):
        if np.all(gg[:mmax-1-cand]==gg[cand:mmax-1]): per=cand; break
    # fit mu_v = P_r + c_r/v for each residue r mod per, v in [V0,mmax]
    V0=mmax//2
    vs=np.arange(V0,mmax)
    res=[]
    for r in range(per):
        idx=[i for i in range(len(vs)) if (vs[i]+1)%per==r]  # need alignment: which v maps to which g
        # simpler: v index -> g position. g[v-1] for step v (v=1..m-1). residue of v mod per.
        vv=np.array([v for v in range(V0,mmax) if v%per==r])
        if len(vv)<50: continue
        y=muv[vv]  # mu_v
        # fit y = P + c/v
        A=np.vstack([np.ones_like(vv),1.0/vv]).T
        cf,_,_,_=np.linalg.lstsq(A,y,rcond=None)
        P,c=cf
        gv=g[(vv[0]-1)%len(g)]  # g at that residue (constant within residue)
        h=gv+P
        res.append((r,gv,P,c,h,c/h))
    s=sum(x[5] for x in res)/per
    print(f"{name}: period={per}  (1/p)sum c/h = {s:.4f}   [target -1.5]")
    for r,gv,P,c,h,ch in res:
        print(f"   r={r} g={gv} P={P:.5f} c={c:.4f} h={h:.4f} c/h={ch:.4f}")
    return s

m=200000
# g=(2,1) tiled
g=np.tile([2,1],m)[:m-1].astype(np.int64)
analyze("g=(2,1)", g, m)
# g=(2,2,1)
g=np.tile([2,2,1],m)[:m-1].astype(np.int64)
analyze("g=(2,2,1)", g, m)
# g=2 const
g=np.full(m,2,dtype=np.int64)
analyze("g=2", g, m)
# g=3 const
g=np.full(m,3,dtype=np.int64)
analyze("g=3", g, m)
