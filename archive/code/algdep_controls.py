import mpmath as mp, pickle, time
mp.mp.dps=80
M=1400
def series_pow(c,DMAX):
    P=[None]*(DMAX+1); P[0]=[mp.mpf(0)]*(M+1); P[0][0]=mp.mpf(1); P[1]=c[:]
    for j in range(2,DMAX+1):
        f=P[j-1]; h=[mp.mpf(0)]*(M+1)
        for n in range(M+1):
            s=mp.mpf(0); lo=max(0,n-M); hi=min(n,M)
            for k in range(lo,hi+1): s+=f[k]*c[n-k]
            h[n]=s
        P[j]=h
    return P
def test(P,dz,dy,Nrow):
    ncols=(dz+1)*(dy+1); rows=[]
    for n in range(Nrow):
        row=[mp.mpf(0)]*ncols
        for j in range(dy+1):
            Pj=P[j]; base=j*(dz+1)
            for i in range(dz+1):
                idx=n-i
                if 0<=idx<=M: row[base+i]=Pj[idx]
        rows.append(row)
    A=mp.matrix(rows)
    for cc in range(ncols):
        nrm=mp.sqrt(sum(A[r,cc]**2 for r in range(Nrow)))
        if nrm>0:
            for r in range(Nrow): A[r,cc]/=nrm
    U,S,V=mp.svd(A); return S[ncols-1]
# control 1: (1-z)^(3/2), algebraic degree 2 ; coeffs via binomial
cA=[mp.mpf(0)]*(M+1)
for n in range(M+1):
    # coeff of z^n in (1-z)^(3/2) = (-1)^n * binom(3/2,n)
    cA[n]=(-1)**n * mp.binomial(mp.mpf('1.5'),n)
PA=series_pow(cA,4)
print('=== (1-z)^(3/2) ALGEBRAIC control ===',flush=True)
for dz,dy in [(2,2),(3,2),(4,3)]:
    nc=(dz+1)*(dy+1); print(f'  box({dz},{dy}) ncols={nc}: smin={mp.nstr(test(PA,dz,dy,min(3*nc+20,M-1)),4)}',flush=True)
# control 2: Li_{5/2}(z)=sum n^{-5/2} z^n, transcendental
cT=[mp.mpf(0)]*(M+1)
for n in range(1,M+1): cT[n]=mp.mpf(n)**mp.mpf('-2.5')
PT=series_pow(cT,4)
print('=== Li_{5/2}(z) TRANSCENDENTAL control ===',flush=True)
for dz,dy in [(2,2),(4,3),(6,4),(8,4)]:
    nc=(dz+1)*(dy+1); print(f'  box({dz},{dy}) ncols={nc}: smin={mp.nstr(test(PT,dz,dy,min(3*nc+20,M-1)),4)}',flush=True)
