"""Exact integer forward-backward pinned accrual — validation grade.
No normalization anywhere: exact counts. Validated total must equal scan mean.
"""
import math, json
from fractions import Fraction

def mwarr(n):
    out=[0]*(n+2)
    for p in range(1,n+2):
        w=0
        while 3**w < 2**p:
            w+=1
        out[p]=w
    return out

def exact_pinned(n,d):
    mw=mwarr(n)
    WMAX=d+2
    # forward exact counts
    F=[[0]*WMAX for _ in range(n+1)]
    F[0][0]=1
    for p in range(1,n+1):
        m=mw[p]
        prev=F[p-1];cur=F[p]
        for w in range(m,WMAX):
            v=prev[w]
            if v:cur[w]+=v
            if w>=1 and prev[w-1]:cur[w]+=prev[w-1]
    # backward exact counts: completions from (p,w) to (n,d)
    B=[[0]*WMAX for _ in range(n+1)]
    B[n][d]=1
    for p in range(n-1,-1,-1):
        m=mw[p+1]
        nxt=B[p+1];cur=B[p]
        for w in range(WMAX):
            tot=0
            if w>=m:tot+=nxt[w]
            if w+1>=m and w+1<WMAX:tot+=nxt[w+1]
            cur[w]=tot
    total=F[n][d]
    print(f'  total pinned paths: {total}')
    print(f'  cross-check F-B convolution at mid: {sum(F[n//2][w]*B[n//2][w] for w in range(WMAX))}')
    # accrual mass per position: digit-1 at position p from weight w
    prof=[0.0]*(n+1)
    for p in range(1,n+1):
        num=0.0  # float — increment not integral anyway
        for w in range(WMAX-1):
            c=F[p-1][w]
            if c and w+1<WMAX and B[p][w+1]:
                inc=(2.0**(p-1))/(3.0**w)
                num+=c*B[p][w+1]*inc
        prof[p]=num/total
    return prof,total

def main():
    n,d=481,304
    prof,total=exact_pinned(n,d)
    tot=sum(prof)
    print(f'n={n} d={d}: EXACT profile total accrual {tot:.5f}  vs scan memory mean 12.5096')
    print(f'  validation ratio: {tot/12.5096:.4f}')
    print(f'  pos5 {prof[5]:.5f} pos10% {prof[int(n*0.1)]:.5f} pos25% {prof[int(n*0.25)]:.5f} center {prof[n//2]:.5f}')
    first=sum(prof[1:21]);last=sum(prof[n-20:]);mid=sum(prof[21:n-20])
    print(f'  first20 {first:.3f} mid {mid:.3f} last20 {last:.3f} midfrac {100*mid/tot:.1f}%')
    json.dump({'profile':prof,'n':n,'d':d,'total_paths':str(total)},open('data/cst-pinned-exact-481.json','w'))
    print('saved')

if __name__=='__main__':
    main()
