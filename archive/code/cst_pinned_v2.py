"""Forward-backward pinned accrual v2 — careful indexing, validated.

Positions 1..n. mw[p] = smallest weight with 3^w >= 2^p (positivity).
F_p(w): forward distribution after p digits. increment for a 1-digit at
position p from weight w: 2^(p-1)/3^w  (scan-consistent).
B_p(w): backward continuation weights to final (n,d).
Accrual expectation at position p: sum_w joint(p,w)*inc / sum_w joint(p,w),
joint(p,w) = F_{p-1}(w) * B_p(w+1)  — paths taking the 1-digit at position p.
"""
import numpy as np, math, json

def mwarr(n):
    out=[0]*(n+2)
    for p in range(1,n+2):
        w=0
        while 3**w < 2**p:
            w+=1
        out[p]=w
    return out

def pinned(n,d):
    mw=mwarr(n)
    WMAX=d+2
    log2=math.log(2.0);log3=math.log(3.0)
    # forward
    F=np.zeros((n+1,WMAX))
    F[0,0]=1.0
    for p in range(1,n+1):
        prev=F[p-1]
        cur=np.zeros(WMAX)
        widx=np.arange(WMAX)
        # 0-digit: stays — valid if w>=mw[p]
        cur+=np.where(widx>=mw[p],prev,0.0)
        # 1-digit: from w-1 to w — valid if w>=mw[p]
        shifted=np.zeros(WMAX);shifted[1:]=prev[:-1]
        cur+=np.where(widx>=mw[p],shifted,0.0)
        s=cur.sum()
        if s>0:cur/=s
        F[p]=cur
    # backward: B_p(w) continuations from (p,w) to (n,d)
    B=np.zeros((n+1,WMAX))
    B[n,d]=1.0
    for p in range(n-1,-1,-1):
        nxt=B[p+1]
        cur=np.zeros(WMAX)
        widx=np.arange(WMAX)
        # from (p,w) digit 0 -> (p+1,w): valid if w>=mw[p+1]
        cur+=np.where(widx>=mw[p+1],nxt,0.0)
        # digit 1 -> (p+1,w+1): valid if w+1>=mw[p+1]; contribution nxt[w+1]
        shifted=np.zeros(WMAX);shifted[:-1]=nxt[1:]
        cur+=np.where(widx+1>=mw[p+1],shifted,0.0)
        s=cur.sum()
        if s>0:cur/=s
        B[p]=cur
    # accrual profile via forward-backward joint
    prof=np.zeros(n+1)
    for p in range(1,n+1):
        prevF=F[p-1]
        # joint over starting weight w: F_{p-1}(w) * B_p(w+1)
        bshift=np.zeros(WMAX)
        bshift[:-1]=B[p][1:]
        joint=prevF*bshift
        z=(prevF*B[p-1]).sum() if p>=1 else 0
        # proper normalization: total path weight through position — use joint sum itself
        js=joint.sum()
        if js<=0:
            continue
        widx=np.arange(WMAX)
        with np.errstate(over='ignore',invalid='ignore'):
            inc=np.exp((p-1)*log2-widx*log3)
        inc=np.clip(inc,0,1e30)
        # mask negligible joint entries to avoid overflow artifacts
        mask=joint>js*1e-12
        num=(joint*inc*mask).sum()
        prof[p]=num/js
    return prof,F,B

def main():
    tests=[(481,304),(1535,969)]
    out={}
    for n,d in tests:
        prof,F,B=pinned(n,d)
        tot=sum(prof)
        print(f'n={n} d={d}: profile total accrual {tot:.4f}')
        # edge/middle partition + density scaling
        pos5=prof[5] if n>5 else 0
        c10=prof[int(n*0.1)];c25=prof[int(n*0.25)];c50=prof[n//2]
        print(f'  pos5 {pos5:.4f}  pos10% {c10:.5f}  pos25% {c25:.5f}  center {c50:.5f}')
        first=sum(prof[1:21]);last=sum(prof[n-20:]);mid=sum(prof[21:n-20])
        print(f'  first20 {first:.3f} mid {mid:.3f} last20 {last:.3f}  midfrac {100*mid/(tot+1e-9):.1f}%')
        out[f'{n}_{d}']={'profile':list(prof),'n':n,'d':d}
    json.dump(out,open('data/cst-pinned-accrual-v2.json','w'))
    print('saved')

if __name__=='__main__':
    main()
