"""mc_products.py — positivity time of A_1,A_2 powers and Sturmian products.

A_g strictly positive iff all entries >0.  Check:
  - min n s.t. A_1^n, A_2^n strictly positive
  - min block length L s.t. EVERY length-L word product is strictly positive
  - Sturmian-specific: every length-L factor of the Sturmian g-word gives STP product
Also Hilbert projective diameter of products.
"""
import numpy as np
from mc_tp import build_A
from mc_build import sturmian_g

def is_pos(M, tol=0):
    return M.min() > tol

def hilbert_diameter(M):
    """Projective (Hilbert) diameter of image of positive orthant under M.
    For positive M: Delta = max_{i,j,k,l} log( M[i,k]M[j,l] / (M[i,l]M[j,k]) ) over
    the 'cross-ratio' formulation: Delta = max_{i,j} log( max_l M[i,l]/M[j,l] * max_k M[j,k]/M[i,k] )? 
    Standard: Delta = log max_{i,j,k,l} (M[i,k] M[j,l])/(M[i,l] M[j,k])."""
    n = M.shape[0]
    # compute all cross ratios M[i,k]M[j,l]/(M[i,l]M[j,k])
    # vectorized: for each (i,j) pair
    best = 0.0
    # Delta = max_{i,j} [ log max_k (M[i,k]/M[j,k]) + log max_l (M[j,l]/M[i,l]) ]
    # = max_{i,j} log( (max_k M[i,k]/M[j,k]) * (max_l M[j,l]/M[i,l]) )
    R = M[:, None, :] / M[None, :, :]   # R[i,j,k] = M[i,k]/M[j,k]
    maxR = R.max(axis=2)                # max_k M[i,k]/M[j,k]
    minR = R.min(axis=2)                # min_k M[i,k]/M[j,k] = 1/max_k M[j,k]/M[i,k]
    # Delta = max_{i,j} log(maxR[i,j] / minR[i,j]) = max_{i,j} log(maxR * max_{i,j}-inverse)
    D = np.log(maxR / minR)
    return D.max()

if __name__ == '__main__':
    for K in (4, 6, 8):
        A1 = build_A(1, K); A2 = build_A(2, K)
        # powers
        for name, A in (('A1', A1), ('A2', A2)):
            M = np.eye(K+1)
            npos = None
            for n in range(1, 4*K+2):
                M = M @ A
                if is_pos(M):
                    npos = n; break
            print(f"K={K} {name}: first strictly-positive power n={npos}")
        # all words up to length L over {1,2}: find min L s.t. all products STP
        # BFS over products; check positivity of each product matrix
        # do it incrementally: maintain set of products by length, check all-entries>0
        Lmax = 2*K+3
        # level 1
        prods = {1: [A1.copy()], 2: [A2.copy()]}
        found = {}
        # check single powers first for combined words
        # We'll do BFS: products of length l = (products length l-1) * A_g
        prev = [A1, A2]
        allpos_len = None
        for l in range(1, Lmax+1):
            if l == 1:
                cur = [A1, A2]
            else:
                cur = [P @ A1 for P in prev] + [P @ A2 for P in prev]
            # but this double counts ordering? P_{word} = A_{g1}A_{g2}...; prepend vs append consistent.
            # check if ALL are strictly positive
            if all(is_pos(M) for M in cur):
                allpos_len = l
                break
            prev = cur
        print(f"K={K}: min word length s.t. ALL 2^l products strictly positive = {allpos_len}")
        # Hilbert diameter of a generic long product
        g = sturmian_g(2000)
        M = np.eye(K+1)
        for v in range(400):
            M = M @ (A1 if g[v]==1 else A2)
            M = M / M.max()
        print(f"K={K}: Hilbert diameter of length-400 Sturmian product ~ {hilbert_diameter(M):.3f}")
