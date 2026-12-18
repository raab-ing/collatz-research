"""Test whether sigma-chain O(1/m) coefficient is a Birkhoff avg over gap letters.
Chain: sigma_1=0; sigma_{v+1} in [0, sigma_v+g_v-1]; count all paths (v=1..m-1).
We compute log C(m) for periodic gap words, extract rate Lambda and c1/c0,
and test linearity in letter frequencies."""
import numpy as np, math

def sigma_count_gaps(gaps):
    """gaps: list/array g_1..g_{m-1} (periodic -> tile). Returns C and final dist."""
    m=len(gaps)+1
    # f: dict sigma->count ; start sigma_1=0 -> f={0:1}
    f={0:1}
    maxs=0
    for gv in gaps:
        # f'[sp]=sum_{sigma>=sp-gv+1} f[sigma], sp in 0..maxs+gv-1
        # build suffix sums over sigma keys
        items=sorted(f.items())
        sig=np.array([k for k,_ in items]); val=np.array([v for _,v in items],dtype=object)
        # use python ints -> object; or float (counts huge -> use log? ) 
        # counts are astronomically large -> use float64 (may overflow for large m)
        # switch to float
        val=val.astype(float)
        # suffix sum: suff[i]=sum_{j>=i} val[j]
        suff=np.zeros(len(sig)+1)
        suff[:-1]=np.cumsum(val[::-1])[::-1]
        newmax=maxs+gv-1
        fp={}
        for sp in range(0,newmax+1):
            # need sum_{sigma>=sp-gv+1} f[sigma]
            thr=sp-gv+1
            idx=np.searchsorted(sig,thr)
            s=suff[idx] if idx<len(suff) else 0.0
            if s>0: fp[sp]=s
        f=fp; maxs=newmax
    return f

def count_total(f): return sum(f.values())

# For asymptotic need large m; float overflows -> work in log or scaled.
# Instead compute log C via DP on log? The recurrence is a sum -> need actual values.
# Use mpmath or scale. Let's use Python integers via dict (exact) for moderate m.
def sigma_count_exact(gaps):
    f={0:1}
    maxs=0
    for gv in gaps:
        # suffix sums as python ints
        items=sorted(f.items())
        sig=[k for k,_ in items]; val=[v for _,v in items]
        suff=[0]*(len(sig)+1)
        for i in range(len(sig)-1,-1,-1): suff[i]=suff[i+1]+val[i]
        import bisect
        newmax=maxs+gv-1
        fp={}
        for sp in range(0,newmax+1):
            thr=sp-gv+1
            idx=bisect.bisect_left(sig,thr)
            s=suff[idx] if idx<len(suff) else 0
            if s: fp[sp]=s
        f=fp; maxs=newmax
    return f

if __name__=='__main__':
    # test small: all g=2 should relate to Catalan-like
    for name,gaps in [('all2',[2]*40),('all1',[1]*40),('alt12',[1,2]*20),('alt21',[2,1]*20)]:
        f=sigma_count_exact(gaps)
        C=count_total(f)
        print(f'{name}: m={len(gaps)+1} C={C}  logC={math.log(C):.4f}')
