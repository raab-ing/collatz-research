"""Exact integer DP for C(L,w0): number of positive paths of length L ending at w0.

Boundary: w_t >= minw[t] for t=1..L, where minw[t] = floor(t/alpha)+1 (irrational)
or floor(t*d/k)+1 (rational, equivalent at records by Lemma BC).
Steps: stay (w->w) or up (w->w+1). Start w_0 = 0.
"""
import math
from fractions import Fraction
from math import comb, gcd, floor

ALPHA = math.log2(3.0)

def minw_irr(t):
    # floor(t/alpha)+1 = floor(t*rho)+1 ; compute exactly via integer compare:
    # w >= minw  <=>  w*alpha > t  <=>  3^w > 2^t  (since alpha=log2 3)
    # floor(t/alpha) = max{w : w*alpha <= t}... careful:
    # w_t*alpha > t  <=>  w_t > t/alpha = t*rho  <=>  w_t >= floor(t*rho)+1
    # floor(t*rho): rho=1/alpha=log_3 2... t/alpha = t*log_3(2)? No:
    # alpha = log2(3), rho = 1/alpha. t/alpha = t*rho. And w*alpha>t <=> w>t/alpha.
    # Exact: w*alpha > t  <=>  2^(w*alpha) > 2^t  <=>  3^w > 2^t.
    # So minw[t] = smallest w with 3^w > 2^t.
    # compute by integer loop/binary search
    lo, hi = 0, t + 2
    while lo < hi:
        mid = (lo + hi) // 2
        if 3 ** mid > 2 ** t:
            hi = mid
        else:
            lo = mid + 1
    return lo

def minw_rat(t, d, k):
    # smallest w with w*k > t*d  <=>  k w - t d >= 1
    # w >= floor(t*d/k)+1
    return (t * d) // k + 1

def C_exact(L, w0, d=None, k=None):
    """Exact count of positive paths length L ending at weight w0.
    If (d,k) given use rational boundary floor(t*d/k)+1 else irrational."""
    if d is not None:
        minw = [minw_rat(t, d, k) for t in range(L + 1)]
    else:
        minw = [minw_irr(t) for t in range(L + 1)]
    # dp[w] = count after t steps
    dp = [0] * (L + 2)
    dp[0] = 1
    for t in range(1, L + 1):
        mw = minw[t]
        nd = [0] * (L + 2)
        # weights possible: 0..t
        for w in range(0, t):
            c = dp[w]
            if c == 0:
                continue
            # stay -> w, allowed if w >= mw
            if w >= mw:
                nd[w] += c
            # up -> w+1, allowed if w+1 >= mw
            if w + 1 >= mw:
                nd[w + 1] += c
        dp = nd
    return dp[w0] if w0 <= L else 0

def record_list(max_weight):
    rows = []
    best = None
    for d in range(1, max_weight + 1):
        k = math.ceil(d * ALPHA)
        while 2 ** k < 3 ** d:
            k += 1
        while k > 1 and 2 ** (k - 1) >= 3 ** d:
            k -= 1
        if 2 ** k <= 3 ** d:
            continue
        eps = k - d * ALPHA
        if best is None or eps < best:
            best = eps
            rows.append((k, d))
    return rows

if __name__ == "__main__":
    # sanity: verify rational vs irrational boundary agree for small record
    for (k, d) in [(27, 17), (46, 29), (65, 41)]:
        bad = 0
        for t in range(1, k + 1):
            if minw_irr(t) != minw_rat(t, d, k):
                bad += 1
        print(f"record ({k},{d}): minw mismatches t<=k: {bad}")
    # small C check vs ballot_iso style: C(K,a) for K<=12 all a
    # compare with brute force for tiny L
    import itertools
    def brute(L, w0, d, k):
        cnt = 0
        for bits in itertools.product([0, 1], repeat=L):
            if sum(bits) != w0:
                continue
            w = 0
            ok = True
            T = 0
            for t, b in enumerate(bits, start=1):
                w += b
                T = k * w - t * d
                if T <= 0:
                    ok = False
                    break
            if ok:
                cnt += 1
        return cnt
    (k, d) = (27, 17)
    for s in [3, 4, 5]:
        L = k - 1 - s
        w0 = d - 2
        c1 = C_exact(L, w0, d, k)
        c2 = brute(L, w0, d, k)
        print(f"k={k} s={s} L={L} w0={w0}: DP={c1} brute={c2} {'OK' if c1==c2 else 'MISMATCH'}")
