"""Forward-backward exact-weight-pinned position-resolved memory accrual.

Population: coefficient-positive words of length n, exact weight d — the scan
ensemble. Measures accrual density A(t) per position, decides edge-vs-middle.
Validated against scan memory means (k=485,s=3: n=481,d=304 mean 12.5096).
"""
import numpy as np, math, json, sys

ALPHA=math.log2(3.0)

def min_weights(n):
    out=[]
    for length in range(1,n+2):
        w=0
        while 3**w < 2**length:
            w+=1
        out.append(w)
    return out

def pinned_profile(n,d):
    WMAX=d+2
    mw=min_weights(n)
    # forward DP normalized — replicate scan indexing exactly
    counts=np.zeros(WMAX);counts[0]=1.0
    mom1=np.zeros(WMAX)
    Fsnap=[]  # snapshots of normalized counts per step (index t = loop var)
    for t in range(n-1):
        minimum=mw[t]
        nc=np.zeros(WMAX+1)
        nm=np.zeros(WMAX+1)
        log_scale=t*math.log(2.0);log3=math.log(3.0)
        # digit 0: weight unchanged
        valid=np.arange(WMAX)>=minimum
        nc[:WMAX]+=np.where(valid,counts,0.0)
        nm[:WMAX]+=np.where(valid,mom1,0.0)
        # digit 1: weight+1 with memory increment
        inc=np.exp(log_scale-np.arange(WMAX)*log3)
        valid1=(np.arange(WMAX)+1)>=minimum
        contrib=np.where(valid1,counts,0.0)
        nc[1:WMAX+1]+=contrib
        nm[1:WMAX+1]+=np.where(valid1,mom1+inc*counts,0.0)
        tot=nc.sum()
        nc/=tot;nm/=tot
        counts=nc[:WMAX];mom1=nm[:WMAX]
        Fsnap.append(counts.copy())
    # validation: memory mean at final weight d
    # final position is n-1 hmm — scan uses parent_length=t+1 — at end t=n-1 -> parent n
    mean_val=mom1[d]/counts[d] if counts[d]>0 else float('nan')
    # backward DP: B_t(w) completions to (n-1 endpoint hmm — alignment — use same length)
    # backward over same step indexing: states after step t. boundary at t=n-1: B=1 at weight d
    Bsnap=[None]*(n-1)
    B=np.zeros(WMAX);B[d]=1.0
    Bsnap[n-2]=B.copy()
    for t in range(n-2,0,-1):
        minimum=mw[t]
        nB=np.zeros(WMAX)
        # reverse of forward transitions from step t-1 -> t hmm — approximate alignment:
        # B_t(w) = B_{t+1}(w) [0-digit] + B_{t+1}(w+1) [1-digit] with validity
        # validity of the TRANSITION at forward step t: weights must be >= mw[t]
        widx=np.arange(WMAX)
        valid=(widx>=minimum)
        nB+=np.where(valid,B,0.0)  # 0-digit: weight same at next
        # 1-digit: from weight w go to w+1: contribution B[w+1] if w+1 >= minimum
        shifted=np.zeros(WMAX)
        shifted[:-1]=B[1:]
        valid1=(widx+1>=minimum)
        nB+=np.where(valid1,shifted,0.0)
        tot=nB.sum()
        if tot>0:nB/=tot
        B=nB
        Bsnap[t-1]=B.copy()
    # product accrual profile
    profile=[]
    for t in range(n-1):
        F=Fsnap[t]
        Bnxt=Bsnap[t] if Bsnap[t] is not None else np.zeros(WMAX)
        widx=np.arange(WMAX)
        inc=np.exp(t*math.log(2.0)-widx*math.log(3.0))
        # accrual transition at forward step t: from weight w to w+1
        # joint weight F_t(w) * B(after transition state)
        shifted=np.zeros(WMAX)
        shifted[:-1]=Bnxt[1:]
        joint=F*shifted
        z=(F*Bnxt).sum()
        if z<=0:
            profile.append(0.0);continue
        profile.append(float((joint*inc).sum()/z))
    return profile,mean_val

def main():
    tests=[(481,304,12.5096),(1535,969,13.2125)]
    out={}
    for n,d,target in tests:
        prof,mean=pinned_profile(n,d)
        print(f'n={n},d={d}: memory-mean validation {mean:.4f} vs scan {target}  profile-total {sum(prof):.3f}')
        # region decomposition
        m=len(prof)
        first=sum(prof[:20]);last=sum(prof[-20:]);mid=sum(prof[20:-20])
        print(f'  first20 {first:.3f}  mid {mid:.3f}  last20 {last:.3f}')
        print(f'  deep-middle density (pos {m//2}): {prof[m//2]:.6f}   edge density (pos 5): {prof[5] if len(prof)>5 else float("nan"):.4f}')
        out[f'{n}_{d}']={'profile':prof,'mean':mean,'n':n,'d':d}
    json.dump(out,open('data/cst-pinned-accrual.json','w'))
    print('saved')

if __name__=='__main__':
    main()
