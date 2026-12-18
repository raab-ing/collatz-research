import pickle, mpmath as mp, time
mp.mp.dps=80
P=pickle.load(open('p4_Ppowers.pkl','rb'))
M=len(P[0])-1
def test(dz,dy,Nrow):
    ncols=(dz+1)*(dy+1)
    rows=[]
    for n in range(Nrow):
        row=[mp.mpf(0)]*ncols
        for j in range(dy+1):
            Pj=P[j]; base=j*(dz+1)
            for i in range(dz+1):
                idx=n-i
                if 0<=idx<=M: row[base+i]=Pj[idx]
        rows.append(row)
    A=mp.matrix(rows)
    for c in range(ncols):
        nrm=mp.sqrt(sum(A[r,c]**2 for r in range(Nrow)))
        if nrm>0:
            for r in range(Nrow): A[r,c]/=nrm
    U,S,V=mp.svd(A)
    return S[ncols-1],S[ncols-2]
for dz,dy in [(10,5),(12,6),(10,6),(14,6)]:
    nc=(dz+1)*(dy+1); Nrow=min(3*nc+40,M-1)
    t=time.time(); smin,s2=test(dz,dy,Nrow)
    print(f'box({dz},{dy}) ncols={nc} Nrow={Nrow}: smin={mp.nstr(smin,4)} s2={mp.nstr(s2,4)} [{time.time()-t:.0f}s]',flush=True)
