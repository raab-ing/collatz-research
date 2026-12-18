import numpy as np
# collapsed b_p in float64 from cseq (p4_cseq.npy: rows p, cols j=0..4)
data=np.load('p4_cseq.npy')  # check shape
print('cseq shape',data.shape)
NP=data.shape[0]-1
rho=-0.10589254302501771533
Y01=1+0.75*rho
v5=np.array([-224,-320,-240,-96,-16])/729.0
# b[p]=data[p,1]+Y01*sum_j v5[j]*data[p-1,j]
b=np.zeros(NP+2)
for p in range(1,NP+1):
    corr=sum(v5[j]*data[p-1,j] for j in range(5))
    b[p]=data[p,1]+Y01*corr
print('b_1..5',b[1:6],' b_100',b[100],' b_1000',b[1000])
# series powers B^j to order N via convolution (float64, FFT-free direct is O(N^2); use np.convolve)
N=6000
# trim b to N+1 (b[0]=0; B(z)=sum_{p>=1} b_p z^p ; note normalization: is there a constant term?)
# B(0)=G(1,1;0)=1 -> B(z)=1+sum b_p z^p. The collapse gives the defect part; check convention.
# Earlier: B(z)=1+sum_{p>=1} b_p z^p with b_p<0. So series coeffs: c0=1, c_p=b_p.
c=np.zeros(N+1); c[0]=1.0; c[1:N+1]=b[1:N+1]
# powers
def ser_mul(f,g,N):
    # truncate to N
    h=np.convolve(f,g)[:N+1]
    return h
P=[np.zeros(N+1) for _ in range(8)]
P[0]=np.zeros(N+1); P[0][0]=1.0
P[1]=c.copy()
for j in range(2,8):
    P[j]=ser_mul(P[j-1],c,N)
# build coefficient-space matrix: col (i,j) = z^i B^j shifted -> coeff_{n-i} in B^j
# M[n, col] = P[j][n-i] for n-i>=0 else 0 ; n=0..Nrow-1
def test(dz,dy,Nrow=4000):
    cols=[]
    for j in range(dy+1):
        for i in range(dz+1):
            col=np.zeros(Nrow)
            # z^i B^j : coeff at power n is P[j][n-i]
            for n in range(Nrow):
                if 0<=n-i<N+1: col[n]=P[j][n-i]
            cols.append(col)
    M=np.array(cols).T  # Nrow x ncols
    # normalize columns
    M=M/np.linalg.norm(M,axis=0,keepdims=True)
    s=np.linalg.svd(M,compute_uv=False)
    return s[-1], s[-2] if len(s)>1 else None, (dz+1)*(dy+1)
for dz,dy in [(4,3),(6,3),(7,3),(6,4),(8,4),(5,4),(4,5),(6,5),(8,5),(6,6),(8,6),(10,5),(10,6),(12,6)]:
    smin,s2,nc=test(dz,dy)
    print(f'box({dz},{dy}) ncols={nc}: smin={smin:.3e} s2={s2:.3e}',flush=True)
