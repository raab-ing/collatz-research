"""Verify the bivariate counting GF  F(z,u) = exp(H(z,u)),
   H(z,u) = sum_{k>=1} (z^k/k) T_k(u),  T_k(u) = sum_{b>k*rho} C(k,b) u^b,
against the exact ballotPosWeight(K,a) = C(K,a) DP.

Also verify the univariate shadow  B(z)=F(z,1)=exp(sum T_k(1) z^k/k)
against ballotWordCount via the Lean-proven convolution.
"""
import math
from math import comb, floor, log
import numpy as np

rho = math.log(2)/math.log(3)          # = 1/alpha ~ 0.6309297536

def minw(t):
    """smallest w with 3^w > 2^t  <=>  w > t*rho (never integer)."""
    return int(math.floor(t*rho)) + 1

def ballot_table(N):
    """dp[t][w] = # positive paths length t ending at weight w. Returns list of dicts."""
    dp = {0: 1}
    rows = [dp]
    for t in range(1, N+1):
        mw = minw(t)
        nd = {}
        for w, c in dp.items():
            if w >= mw:            # stay step -> (t, w)
                nd[w] = nd.get(w, 0) + c
            nw = w + 1             # up step -> (t, w+1)
            if nw >= mw:
                nd[nw] = nd.get(nw, 0) + c
        dp = nd
        rows.append(dp)
    return rows

def T_poly(k):
    """coeffs of T_k(u) = sum_{b>=minw(k)} C(k,b) u^b, as np.array index=b."""
    arr = np.zeros(k+1, dtype=object)   # exact ints
    lo = minw(k)
    for b in range(lo, k+1):
        arr[b] = comb(k, b)
    return arr

def series_exp_bivariate(Hcoef, N):
    """F = exp(H) where H[z^n u^a] given; compute F coeffs n,a<=N via
    F_n = (1/n) sum_{k=1}^n k H_k * F_{n-k}  (z-direction), treating u as
    polynomial coefficient arrays.  H_k(u) is np.array over a.
    Returns F as list over n of np.arrays over a."""
    # H_n(u) arrays
    F = [None]*(N+1)
    F[0] = np.array([1], dtype=object)   # F_0(u) = 1 (only a=0)
    for n in range(1, N+1):
        # F_n = (1/n) * sum_{k=1}^n k * H_k(u) * F_{n-k}(u)   (Cauchy product in u)
        acc = {}
        for k in range(1, n+1):
            Hk = Hcoef[k]              # np.array over a (object ints)
            Fk = F[n-k]
            # convolution in u
            for a1, c1 in enumerate(Hk):
                if c1 == 0: continue
                for a2, c2 in enumerate(Fk):
                    if c2 == 0: continue
                    acc[a1+a2] = acc.get(a1+a2, 0) + k*c1*c2
        # divide by n
        F[n] = np.array([acc.get(a,0)//n if acc.get(a,0)%n==0 else acc.get(a,0)/n
                         for a in range(n+1)], dtype=object)
        # NOTE: exactness — coefficients must be integers; check divisibility
    return F

if __name__ == '__main__':
    N = 14
    rows = ballot_table(N)
    # sanity: ballotWordCount
    print('ballotWordCount:', [sum(rows[t].values()) for t in range(N+1)])

    # Build H coefficients: H_n(u) = T_n(u)/n   (coefficient of z^n is T_n(u)/n)
    Hcoef = [None]*(N+1)
    for k in range(1, N+1):
        Tk = T_poly(k)
        Hcoef[k] = np.array([ (Tk[b]//k if Tk[b]%k==0 else Tk[b]/k) for b in range(k+1)], dtype=object)
        # actually T_k(u)/k is NOT polynomial — H_k = T_k/k as series coeff.
        # For exp recurrence we need k*H_k = T_k.  Keep H_k rational; use exact Fraction-free:
        # F_n = (1/n) sum_k k H_k F_{n-k} = (1/n) sum_k T_k F_{n-k}.  Use T_k directly.
    # redo with T_k (integer) kernels: F_n = (1/n) sum_{k=1}^n T_k(u) * F_{n-k}(u)
    F = [None]*(N+1)
    F[0] = np.array([1], dtype=object)
    for n in range(1, N+1):
        acc = {}
        for k in range(1, n+1):
            Tk = T_poly(k)         # object array over b
            Fk = F[n-k]
            la = len(Tk); lb = len(Fk)
            for a1 in range(la):
                c1 = Tk[a1]
                if c1 == 0: continue
                for a2 in range(lb):
                    c2 = Fk[a2]
                    if c2 == 0: continue
                    acc[a1+a2] = acc.get(a1+a2, 0) + int(c1)*int(c2)
        # divide by n — must be exact
        arr = np.zeros(n+1, dtype=object)
        bad = []
        for a in range(n+1):
            v = acc.get(a, 0)
            if v % n != 0:
                bad.append((a, v))
            arr[a] = v // n
        if bad:
            print(f'  n={n}: NON-INTEGER coefficients at {bad[:5]}')
        F[n] = arr

    # compare F[n][a] vs ballotPosWeight(n,a)
    print('\ncomparison F[z^n u^a] vs ballotPosWeight(n,a):')
    maxerr = 0
    for n in range(N+1):
        for a in range(n+1):
            fv = int(F[n][a]) if a < len(F[n]) else 0
            bv = rows[n].get(a, 0)
            if fv != bv:
                print(f'  MISMATCH n={n} a={a}: F={fv} ballot={bv}')
                maxerr += 1
    print('total mismatches:', maxerr)
    # print a few rows
    for n in (1,2,3,5,8,12,14):
        print(f'n={n}: F_row={[int(x) for x in F[n]]}')
        print(f'      ballot={[rows[n].get(a,0) for a in range(n+1)]}')
