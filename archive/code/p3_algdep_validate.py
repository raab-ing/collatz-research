import numpy as np, json
# period-3 defect series bp_t2t1t1_60k.npy : earlier found npy[i]=b_{i+1}, B(z)=1+sum_{p>=1}b_p z^p
raw=np.load('bp_t2t1t1_60k.npy')
print('raw shape',raw.shape,'raw[:5]',raw[:5])
N=8000
c=np.zeros(N+1); c[0]=1.0
c[1:]=raw[:N]   # b_p = raw[p-1]
# powers via float64 convolution
def mul(f,g):
    return np.convolve(f,g)[:N+1]
P=[None]*6; P[0]=np.zeros(N+1); P[0][0]=1.0; P[1]=c.copy()
for j in range(2,6): P[j]=mul(P[j-1],c)
def test(dz,dy,Nrow=3000):
    ncols=(dz+1)*(dy+1); cols=[]
    for j in range(dy+1):
        for i in range(dz+1):
            col=np.zeros(Nrow)
            # z^i B^j coeff at n = P[j][n-i]
            idx=np.arange(Nrow)-i
            m=(idx>=0)&(idx<=N)
            col[m]=P[j][idx[m]]
            cols.append(col)
    M=np.array(cols).T
    M=M/np.linalg.norm(M,axis=0,keepdims=True)
    s=np.linalg.svd(M,compute_uv=False)
    return s[-1]
for dz,dy in [(4,3),(6,3),(8,4),(6,4),(8,3),(10,4)]:
    print(f'p3 box({dz},{dy}) ncols={(dz+1)*(dy+1)}: smin={test(dz,dy):.3e}',flush=True)
