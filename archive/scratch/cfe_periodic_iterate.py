"""cfe_periodic_iterate.py — iterate a period-d g-word N times; measure Z_N
exponent: Z_N ~ Lam^{N*d} * (N*d)^{-kappa}. Truncate sigma at H.
Also compare: does the REAL one-period count match?
"""
import numpy as np, math

def period_g(k,d):
    """g_v for v=1..d-1 (one full period), no flat tail (use bulk E, no L clip)."""
    # E_v = ceil(k(v-1)/d); g_v = E_{v+1}-E_v for v=1..d-1
    E=[0]*(d+1)
    for v in range(1,d+1):
        num=k*(v-1); E[v]=(num+d-1)//d
        if v==1: E[v]=max(E[v],1)
    return [E[v+1]-E[v] for v in range(1,d)]  # length d-1 transitions? check

def build_period_matrix(g,H):
    """M = product over one period of A_v, A_v(s,sp)=1[sp<=s+g-1], s,sp in 0..H.
    Returns (H+1)x(H+1) numpy float matrix M where f_{next}=M f (column)."""
    n=H+1
    M=np.eye(n)
    for gv in g:
        A=np.zeros((n,n))
        # A[sp, s]? we want f'[sp]=sum_{s>=sp-g+1} f[s] -> column-stochastic-ish
        # build A with A[sp,s]=1 iff sp<=s+gv-1
        for s in range(n):
            cap=s+gv-1
            for sp in range(0,min(cap,H)+1):
                A[sp,s]=1.0
        M=A@M
    return M

def Z_iterate(k,d,N,H=80):
    g=period_g(k,d)
    print(f"k={k} d={d}: period len={len(g)} sum={sum(g)} count2={g.count(2)} count1={g.count(1)} count0={g.count(0)}")
    M=build_period_matrix(g,H)
    # spectral radius
    w=np.linalg.eigvals(M)
    lam=max(abs(w))
    print(f"  spectral radius rho(M)={lam:.6f}  per-step Lambda={lam**(1.0/len(g)):.6f}")
    # Z_N = 1^T M^N e_0
    e0=np.zeros(H+1); e0[0]=1.0
    f=e0.copy()
    Zs=[]
    for i in range(N):
        f=M@f
        Zs.append(f.sum())
    # rescale for display
    print("  Z_N:", ["%.3e"%z for z in Zs])
    if len(Zs)>1:
        ratios=[Zs[i+1]/Zs[i] for i in range(len(Zs)-1)]
        print("  period-to-period ratios:", ["%.5f"%r for r in ratios])
        # effective exponent per period vs N: fit log Z_N = N log lam - kappa log(N*d)
        for kap in [0,0.5,1,1.5]:
            # check Z_N * (N*d)^kap / lam^N constancy
            vals=[Zs[i]*((i+1)*len(g))**kap/(lam**(i+1)) for i in range(len(Zs))]
            print(f"    kappa={kap}: vals={[round(v,4) for v in vals]}")
    return M,g

# test on a medium record: (149,94) period ~94, H=80 might be small; sigma typical O(1) but iterated could grow
M,g=Z_iterate(149,94,6,H=120)
