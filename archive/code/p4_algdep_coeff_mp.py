import numpy as np, mpmath as mp
mp.mp.dps=80
data=np.loadtxt('p4_cseq_mpfr30k.txt')
NP=data.shape[0]-1
rho=mp.mpf('-0.1058925430250177153307918784')
Y01=1+mp.mpf('0.75')*rho
v5=[mp.mpf(x)/729 for x in (-224,-320,-240,-96,-16)]
M=1400  # series order for B^j
b=[mp.mpf(0)]*(NP+1)
for p in range(1,NP+1):
    corr=sum(v5[j]*mp.mpf(str(data[p-1,j])) for j in range(5))
    b[p]=mp.mpf(str(data[p,1]))+Y01*corr
# series coeffs c[0]=1, c[p]=b[p]
c=[mp.mpf(0)]*(M+1); c[0]=mp.mpf(1)
for p in range(1,M+1): c[p]=b[p]
def conv(f,g,N):
    h=[mp.mpf(0)]*(N+1)
    for n in range(N+1):
        s=mp.mpf(0); lo=max(0,n-N); hi=min(n,N)
        for k in range(lo,hi+1):
            s+=f[k]*g[n-k]
        h[n]=s
    return h
# powers P[j]=B^j to order M (need up to index ~Nrow+dz; use M=1400 plenty)
DMAX=8
P=[None]*(DMAX+1); P[0]=[mp.mpf(0)]*(M+1); P[0][0]=mp.mpf(1)
P[1]=c[:]
for j in range(2,DMAX+1):
    P[j]=conv(P[j-1],c,M)
    print('P[%d] done'%j,flush=True)
np.save('p4_Ppowers.npy',np.array([[float(x) for x in Pj[:400]] for Pj in P]))  # rough dump not used
import pickle
with open('p4_Ppowers.pkl','wb') as f: pickle.dump(P,f)
print('saved powers to pkl')
