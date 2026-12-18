"""Exact-arithmetic pinned cone count: boundary 3^W >= 2^j exactly (no floats)."""
import math
from math import comb, floor, ceil, log

gamma = math.log(2)/math.log(3)

def minw_exact(j):
    # smallest W with 3^W >= 2^j  (i.e. W >= j gamma, non-crossing)
    # use exact integer comparison
    W = int(j*gamma)  # start below
    while pow(3,W) < pow(2,j):
        W += 1
    while W > 0 and pow(3,W-1) >= pow(2,j):
        W -= 1
    return W

def count_pinned_cone_exact(k):
    target = minw_exact(k)
    dp = {0:1}
    for j in range(1, k+1):
        mw = minw_exact(j)
        nd = {}
        for w,c in dp.items():
            for nw in (w, w+1):
                if nw >= mw:
                    nd[nw] = nd.get(nw,0)+c
        dp = nd
    return dp.get(target, 0), target

# also verify ceil identity ceil(jq/k)=ceil(j gamma) exactly at upper records
def ceil_identities(k):
    q = minw_exact(k)  # = ceil(k gamma)
    bad = []
    for j in range(1, k):
        a = -((-j*q)//k)  # ceil(jq/k)
        b = minw_exact(j)  # ceil(j gamma)
        if a != b:
            bad.append((j, a, b))
    return q, bad

print('--- exact pinned cone count vs (1/k)C(k,q) ---')
for k in [3, 11, 19, 84, 569]:
    cnt, q = count_pinned_cone_exact(k)
    cat = comb(k,q)
    match = (cat % k == 0 and cnt == cat//k)
    qid, bad = ceil_identities(k)
    print(f'  k={k:4d} q={q:4d} match={match}  ceil-identity-violations={len(bad)}', end='')
    if bad[:3]: print('  e.g.', bad[:3], end='')
    print()
    if not match and cat%k==0:
        print(f'      count={cnt}  catalan={cat//k}  diff={cnt-cat//k}')
