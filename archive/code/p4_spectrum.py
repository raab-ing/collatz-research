import numpy as np
D=729.0/16.0
C=np.array([1,6,15,20,15,6,1],float)
def buildW(N):
    W=np.zeros((N,N))
    # row0 defect
    W[0,0]=14/D; W[0,1]=20/D; W[0,2]=15/D; W[0,3]=6/D; W[0,4]=1/D
    for i in range(1,N):
        for d in range(-2,5):
            j=i+d
            if 0<=j<N:
                W[i,j]=C[d+2]/D
    return W
for N in (150,300):
    W=buildW(N)
    ev=np.linalg.eigvals(W)
    mod=np.abs(ev)
    # eigenvalues near unit circle / near 1
    order=np.argsort(-mod)
    print(f'=== N={N} top |eig| ===')
    for k in order[:12]:
        print(f'  lam={ev[k]:.6f}  |lam|={mod[k]:.6f}')
    # count eigenvalues with |lam|>0.98
    hi=mod[mod>0.98]
    print(f'  #|lam|>0.98: {len(hi)} ; max|lam|={mod.max():.6f}')
    # eigenvalues closest to 1
    d1=np.abs(ev-1)
    idx=np.argsort(d1)[:6]
    print('  closest to 1:',[f'{ev[i]:.5f}(|{mod[i]:.4f}|)' for i in idx])
