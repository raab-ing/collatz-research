import pickle, mpmath as mp, time, sys
mp.mp.dps=80
P=pickle.load(open('p4_Ppowers.pkl','rb'))
M=len(P[0])-1  # series order
def test(dz,dy,Nrow):
    ncols=(dz+1)*(dy+1)
    # build rows n=0..Nrow-1 ; col index k=j*(dz+1)+i
    rows=[]
    for n in range(Nrow):
        row=[mp.mpf(0)]*ncols
        for j in range(dy+1):
            Pj=P[j]
            base=j*(dz+1)
            for i in range(dz+1):
                idx=n-i
                if 0<=idx<=M: row[base+i]=Pj[idx]
        rows.append(row)
    A=mp.matrix(rows)
    # column-normalize for conditioning
    for c in range(ncols):
        nrm=mp.sqrt(sum(A[r,c]**2 for r in range(Nrow)))
        if nrm>0:
            for r in range(Nrow): A[r,c]/=nrm
    t=time.time()
    U,S,V=mp.svd(A)
    return S[ncols-1], S[ncols-2] if ncols>1 else mp.mpf(0), time.time()-t
# test progressively: small boxes first with Nrow~3*ncols
tests=[(4,3),(6,3),(7,3),(6,4),(8,4)]
for dz,dy in tests:
    nc=(dz+1)*(dy+1); Nrow=min(3*nc+30, M-1)
    smin,s2,dt=test(dz,dy,Nrow)
    print(f'box({dz},{dy}) ncols={nc} Nrow={Nrow}: smin={mp.nstr(smin,4)} s2={mp.nstr(s2,4)} [{dt:.0f}s]',flush=True)
