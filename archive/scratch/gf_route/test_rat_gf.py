"""Test the rational-boundary Spitzer GF conjecture:

  F_{k,d}(z,u) = exp( sum_{n>=1} (z^n/n) * T^{(k,d)}_n(u) ),
  T^{(k,d)}_n(u) = sum_{b : b*k > n*d} C(n,b) u^b      (single-horizon rational tail)

vs the exact rational DP count M_{k,d}(L,w) = #{length-L paths, w_t*k>t*d forall t,
ending at weight w}.

For the irrational case the analog T_n(u)=sum_{b>n*rho}C(n,b)u^b gave F=exp(H)
VERIFIED. Here threshold is n*d/k (rational). Test on small records.
"""
import math, json
from math import comb
import numpy as np

rho = math.log(2)/math.log(3)
recs = [tuple(r) for r in json.load(open('scratch/gf_route/records.json'))]

def minw_rat(t, d, k):
    # smallest w with w*k > t*d  <=>  w >= floor(t*d/k)+1
    return (t*d)//k + 1

def rat_table(Lmax, d, k):
    """rows[t] = dict w->count for rational boundary."""
    dp = {0:1}
    rows=[dp]
    for t in range(1,Lmax+1):
        mw = minw_rat(t,d,k)
        nd={}
        for w,c in dp.items():
            if w>=mw: nd[w]=nd.get(w,0)+c
            nw=w+1
            if nw>=mw: nd[nw]=nd.get(nw,0)+c
        dp=nd; rows.append(dp)
    return rows

def T_rat_poly(n, d, k):
    """coeffs of T^{(k,d)}_n(u)=sum_{b: bk>nd} C(n,b) u^b ; threshold b>n*d/k."""
    arr = np.zeros(n+1, dtype=object)
    # b*k > n*d  <=>  b > n*d/k ; smallest integer b = floor(n*d/k)+1
    lo = (n*d)//k + 1
    for b in range(lo, n+1):
        arr[b] = comb(n,b)
    return arr

def gf_series(N, d, k):
    """F_n(u) coefficients of exp(sum z^n/n T_n(u)) via F_n=(1/n)sum_k T_k F_{n-k}."""
    F=[None]*(N+1)
    F[0]=np.array([1],dtype=object)
    # precompute T polys
    Tp=[None]*(N+1)
    for n in range(1,N+1):
        Tp[n]=T_rat_poly(n,d,k)
    for n in range(1,N+1):
        acc={}
        for kk in range(1,n+1):
            Tk=Tp[kk]; Fk=F[n-kk]
            for a1,c1 in enumerate(Tk):
                if c1==0: continue
                for a2,c2 in enumerate(Fk):
                    if c2==0: continue
                    acc[a1+a2]=acc.get(a1+a2,0)+int(c1)*int(c2)
        arr=np.zeros(n+1,dtype=object); bad=[]
        for a in range(n+1):
            v=acc.get(a,0)
            if v%n!=0: bad.append((a,v))
            arr[a]=v//n
        if bad: print(f'  n={n} NONINTEGER {bad[:4]}')
        F[n]=arr
    return F

for (k,d) in [(27,17),(46,29),(65,41)]:
    N=k  # compute up to full record length? too big for k=65 -> N=65, T polys degree n -- ok-ish
    N=min(k, 30)   # test moderate N first
    print(f'=== record ({k},{d}) test N={N} ===')
    rows = rat_table(N,d,k)
    F = gf_series(N,d,k)
    mism=0
    for n in range(N+1):
        for a in range(n+1):
            fv=int(F[n][a]) if a<len(F[n]) else 0
            bv=rows[n].get(a,0)
            if fv!=bv:
                mism+=1
                if mism<8: print(f'  MISM n={n} a={a}: GF={fv} DP={bv}')
    print(f'  total mismatches={mism}')
