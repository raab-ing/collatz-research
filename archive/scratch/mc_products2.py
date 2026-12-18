"""mc_products2.py — positivity via Boolean support semigroup (dedup BFS).

support(P@Q)[i,j] = OR_k support(P)[i,k] & support(Q)[k,j].
A product is strictly positive iff its support is all-ones.
Track distinct supports by length; find min L s.t. ALL words length L positive.
Also: for the Sturmian word specifically, positivity time of its factors.
"""
import numpy as np
from itertools import product as iproduct
from mc_tp import build_A
from mc_build import sturmian_g

def boolmul(P, Q):
    # P,Q boolean (0/1). result[i,j] = any_k P[i,k]&Q[k,j]
    return ((P[:, :, None] & Q[None, :, :]).any(axis=1)).astype(np.uint8)
    # careful: this gives [i,j] = any_k P[i,k] Q[k,j] -> dims: P[:,k] Q[k,j]

def boolmul2(P, Q):
    # (P@Q)[i,j] = sum_k P[i,k] Q[k,j]; boolean OR
    return ((P[:, None, :] & Q[None, :, :]).any(axis=2)).astype(np.uint8)
    # P[:,None,:] is [i,1,k]; Q[None,:,:] is [1,k,j]; AND -> [i,k,j]; any over k(axis1)? 
    # Let me be careful below instead.

def bool_mul(P, Q):
    # result[i,j] = OR_k P[i,k] AND Q[k,j]
    # P[:, :, None]: [i,k,1]; Q.T? use einsum-like
    inter = P[:, :, None] & Q.T[None, :, :]  # [i,k,j] = P[i,k]&Q[j,k]... wrong
    # simplest correct: for each k, outer(P[:,k], Q[k,:])
    n = P.shape[0]
    R = np.zeros((n,n), dtype=np.uint8)
    for k in range(n):
        if P[:,k].any() and Q[k,:].any():
            R |= (P[:,k:k+1] & Q[k:k+1,:])
    return R

def key(M):
    return M.tobytes()

if __name__ == '__main__':
    # quick self-test of bool_mul vs real product support
    rng=np.random.default_rng(0)
    P=(rng.random((4,4))<0.5).astype(np.uint8); Q=(rng.random((4,4))<0.5).astype(np.uint8)
    B=bool_mul(P,Q); R=(P.astype(float)@Q.astype(float))
    print("bool_mul ok:", np.array_equal(B, (R>0).astype(np.uint8)))

    for K in (3,4,5,6,7,8,10):
        A1 = (build_A(1,K)>0).astype(np.uint8)
        A2 = (build_A(2,K)>0).astype(np.uint8)
        # level sets of distinct supports
        levels = {1: {key(A1): A1.copy(), key(A2): A2.copy()}}
        # also track all products (with multiplicity not needed for support)
        prev_supports = [A1.copy(), A2.copy()]
        allpos_len = None
        # We need: min L such that EVERY word of length L gives positive product.
        # Equivalently: the set of non-positive supports is empty at level L.
        # BFS levels: S_l = { support(w) : |w|=l }. |S_l| can shrink via dedup.
        S = {key(A1):A1.copy(), key(A2):A2.copy()}
        for l in range(2, 60):
            newS = {}
            for M in S.values():
                for A in (A1,A2):
                    N = bool_mul(M, A)
                    newS[key(N)] = N
            S = newS
            # check: is every support all-ones?
            if all(M.all() for M in S.values()):
                allpos_len = l
                break
            if l > 3*K and len(S) > 200000:
                print(f"K={K}: support count exploded {len(S)} at l={l}")
                break
        print(f"K={K}: #distinct supports at level {l} = {len(S)}; all-positive at L={allpos_len}")
