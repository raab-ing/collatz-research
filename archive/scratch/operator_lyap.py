"""operator_lyap.py — Lyapunov exponents of truncated survival cocycle F_{v+1}=L_{g_v}F_v.

L_g on augmented St=(1,S(1),...,S(K)) [index 0..K]:
  (L_g S)(t)=sum_{u>=max(t-g+1,0)}^K St(u), t=1..K ; row0 fixed.
Compute lambda_1,lambda_2 via QR products over Sturmian g-word (long run).
Also growth exponent of ||F_v|| and direction convergence proxy.
"""
import numpy as np, math

K=40
def build(g):
    M=np.zeros((K+1,K+1))
    M[0,0]=1.0
    for t in range(1,K+1):
        lo=max(t-g+1,0)
        for u in range(lo,K+1):
            M[t,u]=1.0
    return M
M={1:build(1),2:build(2)}
ALPHA=math.log(3)/math.log(2)
def gword(m):
    v=np.arange(1,m+1,dtype=np.float64);phi=(ALPHA*(v-1.0))%1.0
    return (phi>=2.0-ALPHA).astype(int)+1

m=40000
g=gword(m)
# QR-based Lyapunov: iterate F=Q R, accumulate log diag R
Q=np.eye(K+1); logs=np.zeros(K+1)
# better: standard algorithm with reorthonormalization
A=np.eye(K+1)
# Use method: maintain Q, multiply M@Q, QR, accumulate log|diag|
Qm=np.eye(K+1); acc=np.zeros(K+1)
for v in range(1,m):
    gv=int(g[v-1])
    B=M[gv]@Qm
    q,r=np.linalg.qr(B)
    # fix signs
    s=np.sign(np.diag(r));s[s==0]=1
    q=q*s; r=r*s[:,None]
    acc+=np.log(np.abs(np.diag(r)))
    Qm=q
acc/=m
print("Lyapunov exponents (K=%d, m=%d):"%(K,m))
print(np.sort(acc)[::-1])
print("top two:",np.sort(acc)[-1],np.sort(acc)[-2],"gap:",np.sort(acc)[-1]-np.sort(acc)[-2])
# also ||F_v|| growth for a fixed init
F=np.zeros(K+1);F[0]=1.0;F[1]=1.0  # S(0)=1,S(1)=1-ish
norms=[]
for v in range(1,m):
    gv=int(g[v-1]);F=M[gv]@F;norms.append(np.linalg.norm(F))
    if v%5000==0: F=F/np.linalg.norm(F)
norms=np.array(norms)
# log-log slope of growth (rescaled every 5000 -> not clean); do raw over first 20000
F=np.zeros(K+1);F[0]=1.0;F[1]=1.0;lg=[]
for v in range(1,20001):
    gv=int(g[v-1]);F=M[gv]@F;lg.append(math.log(np.linalg.norm(F)))
lg=np.array(lg)
print("log||F_v|| slope (should ~ lambda_1):",np.polyfit(np.arange(1,20001),lg,1)[0])
