import numpy as np, math, sys
ALPHA=math.log2(3.0);rho=1/ALPHA;beta=ALPHA-1
def minw_arr(n):
    out=np.zeros(n+2,dtype=int)
    for p in range(1,n+2):
        w=0
        while 3**w<2**p:w+=1
        out[p]=w
    return out
def backB_raw(n,d):
    # returns B[p][w] = raw count of positive paths (p,w)->(n,d), in LOG space
    # plus we rescale per position to avoid overflow, tracking log-norm
    mw=minw_arr(n);WMAX=d+3
    logB=np.full((n+1,WMAX),-np.inf);logB[n,d]=0.0
    lognorm=np.zeros(n+1)  # lognorm[p] = sum of log s_q for q>=p (to add back)
    widx=np.arange(WMAX)
    logn=np.zeros(n+1)
    for p in range(n-1,-1,-1):
        m=mw[p+1];nxt=logB[p+1];cur=logB[p]
        # digit0: (p,w)->(p+1,w); digit1: (p,w)->(p+1,w+1)
        v0=np.where(widx>=m,nxt, -np.inf)          # arrive weight w
        v1=np.where(widx+1>=m, np.concatenate(([-np.inf],nxt[:-1])), -np.inf)  # arrive w+1 => prev index w
        # cur[w] = logaddexp(v0[w], v1[w])
        cur[:]=np.logaddexp(v0,v1)
        # normalize: subtract log of partition sum at this p (for stability)
        finite=cur[np.isfinite(cur)]
        if len(finite)==0:
            continue
        mx=finite.max()
        s=np.exp(finite-mx).sum()
        logn[p]=np.log(s)+mx   # = log(sum exp(cur)) = log partition
        cur[:]-=logn[p]
    # now logB[p][w] is count divided by prod_{q=p}^{n-1} exp(logn[q])... careful:
    # we subtracted logn[q] at each step q, and cur[p] got -logn[p]; the value at p
    # was built from nxt=p+1 values already normalized. raw count = logB[p][w] + sum_{q=p}^{n-1} logn[q]
    cum=np.zeros(n+1)
    for p in range(n-1,-1,-1):
        cum[p]=cum[p+1]+logn[p]
    return logB,cum,logn

def logG(logB,cum,p,w):
    v=logB[p,w]
    if not np.isfinite(v):return -np.inf
    return v+cum[p]

if __name__=='__main__':
    n,d=3643,round((n:=3643 and 3643,0)[0] if False else 0)  # placeholder
