"""operator_unipotent.py — check if truncated survival cocycle matrices are unipotent.

L_g on augmented vector St=(1,S(1),...,S(K)) [index 0..K]:
  (L_g S)(t) = sum_{u>=t-g+1} St(u)   for t=1..K ; (L_g S)(0)=1 fixed.
Z_v = g_v + sum_{t>=1} S(t)  (linear functional, = g_v + mu_v).
S_{v+1} = L_{g_v} S_v / Z_v  -> projective unipotent cocycle if L_g unipotent.
Compute eigenvalues of L_1, L_2 and products for K=30.
"""
import numpy as np

K=30
def build(g):
    # augmented index 0..K ; row 0 fixed -> identity row e_0
    M=np.zeros((K+1,K+1))
    M[0,0]=1.0
    for t in range(1,K+1):
        for u in range(0,K+1):
            if u>=t-g+1:
                M[t,u]=1.0
    return M

M1=build(1); M2=build(2)
for name,M in [("L1",M1),("L2",M2)]:
    w=np.linalg.eigvals(M)
    print(name,"eigenvalues (rounded):",np.round(np.sort_complex(w),6))
    # nilpotency index of M-I
    N=M-np.eye(K+1)
    Np=np.eye(K+1);idx=0
    while np.max(np.abs(Np@N))>1e-9 and idx<K+2:
        Np=Np@N;idx+=1
    print("  nilpotency index of M-I ~",idx)
# products L1,L2 alternating
for seq in [[1,2,1,2,1,2],[2,1,2,1,2,1],[1,1,2,2,1,2,2,1]]:
    P=np.eye(K+1)
    for g in seq: P=(build(g)@P)
    w=np.linalg.eigvals(P)
    mx=np.max(np.abs(w))
    print("prod",seq,"max|eig|=",mx," all~1?",np.allclose(np.abs(w),1,atol=1e-6))
# growth of ||prod L_{g_j}|| for random/QP g sequence
gseq=(np.arange(200)%3!=0).astype(int)+1  # pseudo
P=np.eye(K+1);norms=[]
import math
ALPHA=math.log(3)/math.log(2)
for v in range(1,300):
    gv=1 if ((ALPHA*(v-1))%1.0)>=2-ALPHA else 2
    P=build(gv)@P
    norms.append(np.linalg.norm(P,2))
print("norm growth (log-log slope):",np.polyfit(np.log(np.arange(1,300)),np.log(norms),1)[0])
