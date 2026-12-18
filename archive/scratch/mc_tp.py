"""mc_tp.py — corrected unnormalized cocycle A_g + total-positivity checks.

A_g (K+1)x(K+1), coords 0..K:
  row 0: [g, 1, 1, ..., 1]          -> F_{v+1}(0) = g F(0) + sum_{u>=1} F(u) = Z_v * F_v(0)
  row t>=1: ones in cols max(t-g+1,0)..K   -> (A_g F)(t) = suffix sum
Then S_v = F_v / F_v(0) (S(0)=1), mu_v = sum_{t>=1} F_v(t)/F_v(0).
"""
import numpy as np
from itertools import combinations

def build_A(g, K):
    M = np.zeros((K+1, K+1))
    M[0, :] = 1.0
    M[0, 0] = float(g)
    for t in range(1, K+1):
        lo = max(t - g + 1, 0)
        for u in range(lo, K+1):
            M[t, u] = 1.0
    return M

def minors_signs(M, tol=1e-9):
    """Return (min_val, min_loc, n_neg) over all square submatrices."""
    n = M.shape[0]
    minv = np.inf; minloc=None; nneg=0; nzero=0; ntot=0
    for k in range(1, n+1):
        for rows in combinations(range(n), k):
            for cols in combinations(range(n), k):
                sub = M[np.ix_(rows, cols)]
                d = round(np.linalg.det(sub), 9)
                ntot += 1
                if d < -tol:
                    nneg += 1
                if abs(d) <= tol:
                    nzero += 1
                if d < minv:
                    minv = d; minloc=(k,rows,cols,d)
    return minv, minloc, nneg, nzero, ntot

if __name__ == '__main__':
    K = 5
    for g in (1,2):
        A = build_A(g,K)
        print(f"A_{g} (K={K}):")
        print(A.astype(int))
        mv, loc, nneg, nzero, ntot = minors_signs(A)
        print(f"  minors: total={ntot} neg={nneg} zero={nzero} min={mv} at {loc}")
        print()
    # verify dynamics vs advSv recursion
    print("=== dynamics check ===")
    K = 8
    rng = np.random.default_rng(1)
    F = rng.random(K+1); F[0]=1.0
    for g in (1,2):
        A = build_A(g,K)
        F2 = A @ F
        mu = F[1:].sum()/F[0]
        Z = g + mu
        S_next = F2/F2[0]
        # direct advSv-style
        S = F/F[0]
        J = np.zeros(K+2); J[0]=1+S[1:].sum()
        suff=0.0
        for a in range(K,0,-1):
            suff+=S[a]; J[a]=suff
        Sn=np.zeros(K+1);Sn[0]=1.0
        for t in range(1,K+1):
            a=t-g+1;aa=max(a,0);aa=min(aa,K+1)
            Sn[t]=J[aa]/Z if aa<=K else 0.0
        print(f"g={g}: maxerr={np.max(np.abs(S_next-Sn)):.2e}")
