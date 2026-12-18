"""mc_gap.py — Lyapunov gap lambda1-lambda2 vs K (confirm ~c/K^2),
and Hilbert diameter of Sturmian block products of length ~2K.
"""
import numpy as np, math, sys
from numba import njit
from mc_tp import build_A
from mc_build import sturmian_g

@njit(cache=True)
def garr(m):
    out=np.empty(m,dtype=np.int64)
    for v in range(m):
        phi=(math.log(3.0)/math.log(2.0)*v)%1.0
        out[v]=2 if phi>=2.0-math.log(3.0)/math.log(2.0) else 1
    return out

def lyap_gap(K, m):
    A1=build_A(1,K);A2=build_A(2,K)
    g=garr(m)
    # QR iteration for top-2 exponents: maintain orthonormal Q, accumulate log|diag R|
    n=K+1
    Q=np.eye(n)
    # use two-pass: full QR gives all exponents; take top two
    acc=np.zeros(n)
    for v in range(m):
        A=A1 if g[v]==1 else A2
        B=A@Q
        q,r=np.linalg.qr(B)
        s=np.sign(np.diag(r));s[s==0]=1
        q=q*s;r=r*s[:,None]
        acc+=np.log(np.abs(np.diag(r)))
        Q=q
    acc/=m
    acc=np.sort(acc)[::-1]
    return acc[0],acc[1],acc[0]-acc[1]

def hilbert_diam(M):
    R=M[:,None,:]/M[None,:,:]
    maxR=R.max(axis=2);minR=R.min(axis=2)
    return np.log(maxR/minR).max()

if __name__=='__main__':
    m=30000
    print("K   lambda1   lambda2   gap     gap*K^2")
    for K in [20,30,40,60,80]:
        l1,l2,gap=lyap_gap(K,m)
        print(f"{K:3d} {l1:.5f} {l2:.5f} {gap:.5f} {gap*K*K:.2f}")
    # Hilbert diameter of block products length L=2K (Sturmian)
    print("\nHilbert diameter of Sturmian products:")
    gfull=garr(400000)
    for K in [20,40,80]:
        A1=build_A(1,K);A2=build_A(2,K)
        for L in [K,2*K,3*K]:
            # sample a few windows
            diams=[]
            for s in range(0,20000,L*3):
                M=np.eye(K+1)
                for v in range(s,s+L):
                    M=M@(A1 if gfull[v]==1 else A2)
                M=M/M.max()
                diams.append(hilbert_diam(M))
            print(f"  K={K} L={L}: Delta mean={np.mean(diams):.2f} max={np.max(diams):.2f}")
