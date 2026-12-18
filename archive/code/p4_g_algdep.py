import numpy as np, mpmath as mp, pickle, time
mp.mp.dps=80
data=np.loadtxt('p4_cseq_mpfr30k.txt')
NP=data.shape[0]-1
M=1200
# candidate series: G_col_j(z)=sum_p data[p,j] z^p  (raw propagator columns)
# test j=1 (the collapse's main term) and j=0
for jcol in (1,0):
    c=[mp.mpf(0)]*(M+1)
    for p in range(M+1): c[p]=mp.mpf(str(data[p,jcol]))
    print(f'col{jcol}: c0={mp.nstr(c[0],4)} c1={mp.nstr(c[1],4)} c100={mp.nstr(c[100],4)} c500={mp.nstr(c[500],4)}',flush=True)
    # powers up to y-deg 4
    DMAX=4
    P=[None]*(DMAX+1); P[0]=[mp.mpf(0)]*(M+1); P[0][0]=mp.mpf(1); P[1]=c[:]
    for jj in range(2,DMAX+1):
        f=P[jj-1]; h=[mp.mpf(0)]*(M+1)
        for n in range(M+1):
            s=mp.mpf(0); lo=max(0,n-M); hi=min(n,M)
            for k in range(lo,hi+1): s+=f[k]*c[n-k]
            h[n]=s
        P[jj]=h
        print(f'  P{jj} done',flush=True)
    def test(dz,dy,Nrow):
        ncols=(dz+1)*(dy+1); rows=[]
        for n in range(Nrow):
            row=[mp.mpf(0)]*ncols
            for jj in range(dy+1):
                Pj=P[jj]; base=jj*(dz+1)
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
    for dz,dy in [(6,3),(8,4),(6,4)]:
        nc=(dz+1)*(dy+1); Nrow=min(3*nc+30,M-1)
        smin=test(dz,dy,Nrow)
        print(f'  col{jcol} box({dz},{dy}) ncols={nc}: smin={mp.nstr(smin,4)}',flush=True)
