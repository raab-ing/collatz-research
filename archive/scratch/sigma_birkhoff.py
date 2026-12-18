"""Test Birkhoff hypothesis: is sigma-chain O(1/m) coeff determined by gap-letter
frequencies?  Compute Z_m for periodic gap words (exact ints), extract
Lambda and c1/c0, compare across same-frequency different-arrangement words."""
import bisect, math
import numpy as np

def sigma_dp_series(gaps, checkpoints):
    """Run DP over gap sequence (tiled if periodic); return {m: C(m)} at checkpoints.
    gaps: base period list; we iterate steps v=1,2,... applying gaps[v%p]."""
    p=len(gaps)
    f={0:1}; maxs=0; res={}
    # step index v=1.. ; gap for step v is gaps[(v-1)%p]
    v=0
    maxstep=max(checkpoints)
    while v<maxstep:
        gv=gaps[v%p]; v+=1
        items=sorted(f.items())
        sig=[k for k,_ in items]; val=[x for _,x in items]
        suff=[0]*(len(sig)+1)
        for i in range(len(sig)-1,-1,-1): suff[i]=suff[i+1]+val[i]
        newmax=maxs+gv-1
        fp={}
        for sp in range(0,newmax+1):
            thr=sp-gv+1
            idx=bisect.bisect_left(sig,thr)
            s=suff[idx] if idx<len(suff) else 0
            if s: fp[sp]=s
        f=fp; maxs=newmax
        # number of transitions done = v ; C at 'time' v is sum f  (sigma_1=0 start)
        if v in checkpoints: res[v]=sum(f.values())
    return res

def fit_rate_c1(ms, Cs):
    """fit logC = m logL -1.5 log m + A + B/m  -> return (L, B/c0-ish).
    Use last several m for asymptotic."""
    ms=np.array(ms,float); Cs=np.array(Cs,float)
    # model: logC = m*lL -1.5*log(m)+A + B/m
    # unknowns lL,A,B ; linear in (m, -1.5logm, 1, 1/m)
    X=np.column_stack([ms, -1.5*np.log(ms), np.ones_like(ms), 1.0/ms])
    y=np.log(Cs)
    coef,res,_,_=np.linalg.lstsq(X,y,rcond=None)
    lL,A,B=coef[0],coef[2],coef[3]
    return math.exp(lL), B, math.sqrt(res[0]/len(ms)) if len(res) else 0

if __name__=='__main__':
    words={
      'all2':[2],
      'alt12':[1,2],'alt21':[2,1],
      'p3_112':[1,1,2],'p3_121':[1,2,1],'p3_211':[2,1,1],
      'p4_1122':[1,1,2,2],'p4_1212':[1,2,1,2],'p4_1221':[1,2,2,1],
    }
    # checkpoints: multiples of period up to ~600
    for name,g in words.items():
        p=len(g); cps=[p*q for q in range(40,81)]  # m=40p..80p
        res=sigma_dp_series(g,set(cps))
        ms=sorted(res); Cs=[res[m] for m in ms]
        L,B,rms=fit_rate_c1(ms,Cs)
        freq1=g.count(1)/p; freq2=g.count(2)/p
        print(f'{name:8s} p={p} f1={freq1:.3f} f2={freq2:.3f}  Lambda={L:.5f}  B(=c1/c0)={B:.4f}  rms={rms:.2e}')
