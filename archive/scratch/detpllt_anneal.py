"""detpllt_anneal.py — annealed PF rate via dense numpy power iteration."""
import numpy as np, math

def build_T(g,H):
    T=np.zeros((H+1,H+1))
    for sp in range(H+1):
        smin=max(0,sp-g+1)
        T[sp,smin:]=1.0
    return T

def pf(M,niter=4000):
    H=M.shape[0]-1
    v=np.ones(H+1)/(H+1)
    for _ in range(niter):
        w=M@v; n=w.sum()
        if n==0: return 0
        v=w/n
    Mv=M@v
    return float(v@Mv/(v@v))

ALPHA=math.log(3)/math.log(2)  # log2 3
p2=ALPHA-1.0
print("alpha=",ALPHA," p2=",p2," Lam target=2.839514")
for H in [80,160,320]:
    T1=build_T(1,H); T2=build_T(2,H)
    M=(1-p2)*T1+p2*T2
    lam=pf(M,6000)
    l2=pf(T2,6000); l1=pf(T1,6000)
    print(f"H={H}: annealed={lam:.5f}  g=2:{l2:.5f}  g=1:{l1:.5f}")
