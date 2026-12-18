"""Explore D(w) distribution over first-crossing words at record length k=27.
D(w) = [2^{-k} P(w)]_{Delta}, Delta = 2^k - 3^q. Danger requires D in small window.
Test: equidistribution? small-end bias? normalized minimum vs prediction?
"""
import math
gamma = math.log(2)/math.log(3)

def enum_first_crossing(k):
    """enumerate all first-crossing words at length k (interior cone, deficient total).
    Returns list of words as tuples. k=27 -> 312455 expected."""
    q_target = int(math.floor(k*gamma))
    words = []
    w = [0]*k
    # recursion with cone pruning: at prefix length t, need W_t >= ceil((t)gamma) for all t<k
    import sys
    sys.setrecursionlimit(10000)
    def rec(t, W):
        if t == k:
            if W == q_target and 3**q_target < 2**k:
                words.append(tuple(w))
            return
        # interior cone constraint applies for positions t+1 < k strictly; at t+1=k allow deficient end
        for b in (0,1):
            w[t] = b
            W2 = W + b
            t2 = t + 1
            if t2 < k:
                # cone: W2 >= (t2) gamma  => 3^W2 >= 2^t2 exactly
                if pow(3,W2) >= pow(2,t2):
                    # pruning: can still reach q_target?
                    if W2 + (k - t2) >= q_target and W2 <= q_target:
                        rec(t2, W2)
            else:
                rec(t2, W2)
        w[t] = 0
    rec(0, 0)
    return words, q_target

def P_word(w):
    q = sum(w); total = 0; l = 0
    for t in range(len(w)):
        if w[t]==1:
            l += 1; total += 2**t * 3**(q-l)
    return total, q

k = 27
words, q = enum_first_crossing(k)
print(f'k={k}: enumerated {len(words)} first-crossing words (Catalan prediction {math.comb(k,q)//k})')

Delta = 2**k - 3**q
print(f'Delta = {Delta} = 2^{k} - 3^{q},  Delta/2^k = {Delta/2**k:.6f}')
inv2k = pow(2, -k, Delta)

Ds = []
for w in words:
    P,_ = P_word(w)
    D = (inv2k * P) % Delta
    Ds.append(D)

# equidistribution test of D/Delta in [0,1)
fracs = sorted(D/Delta for D in Ds)
n = len(fracs)
print(f'\n--- distribution of D/Delta over {n} words ---')
for thr in [0.001, 0.01, 0.1, 0.5]:
    cnt = sum(1 for f in fracs if f < thr)
    print(f'  frac below {thr}: {cnt/n:.5f}  (uniform prediction {thr})')
# KS-ish: max deviation
maxdev = max(abs((i+1)/n - f) for i,f in enumerate(fracs))
print(f'  max empirical-CDF deviation from uniform: {maxdev:.4f} (~1/sqrt(n) = {1/math.sqrt(n):.4f})')

# normalized minimum: danger needs D/Delta ~< ck/Delta; ck/Delta here:
print(f'\n  danger window: D < ~k = {k}, as fraction of Delta: {k/Delta:.3e}')
print(f'  min D/Delta = {fracs[0]:.6e},  uniform-min prediction ~1/n = {1/n:.3e}')
print(f'  min D absolute = {Ds[fracs.index(fracs[0])] if False else min(Ds)},  k = {k}')
mind = min(Ds)
print(f'  => is min D anywhere near the danger window [0,{k}]?  min D = {mind}, ratio minD/k = {mind/k:.3e}')
# also second smallest etc
ds_sorted = sorted(Ds)
print('  five smallest D values:', ds_sorted[:5])
print('  as multiples of k:', [round(x/k,2) for x in ds_sorted[:5]])
