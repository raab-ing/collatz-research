"""Verify GPT-6.3 Astra round-3 claims numerically.
Claim (29): at strict lower frac-part records k of gamma, floor(jq/k)=floor(j*gamma), q=floor(k*gamma)
Claim (30): |E_k| (first-crossing words at length k) = (1/k) C(k, q)
Claim (31): upper records: pinned cone count = (1/k) C(k, ceil(k*gamma))
"""
import math
from math import comb, floor, ceil

gamma = math.log(2)/math.log(3)

def frac(x): return x - floor(x)

# find strict lower and upper fractional-part records of gamma up to K
def records(K):
    lows, ups = [], []
    bestlo, bestup = 2.0, -1.0
    # track min of {j gamma} and max of {j gamma} (equiv min of 1-{j gamma})
    minf, maxf = 2.0, -1.0
    for k in range(1, K+1):
        f = frac(k*gamma)
        if f < minf:
            minf = f; lows.append(k)
        if f > maxf:
            maxf = f; ups.append(k)
    return lows, ups

lows, ups = records(3000)
print('strict lower records {kgamma} up to 3000:', lows[:20])
print('strict upper records {kgamma} up to 3000:', ups[:20])

# certificate record lengths from the program: 485, 1054, 24727 -- check membership
print('\n485 in lows?', 485 in lows, ' 1054 in lows?', 1054 in lows)
print('485 in ups?', 485 in ups, ' 1054 in ups?', 1054 in ups)

# --- verify floor identity (29) at lower records ---
print('\n--- floor identity floor(jq/k)=floor(j gamma) at lower records ---')
for k in lows[:12]:
    q = floor(k*gamma)
    ok = all(floor(j*q/k) == floor(j*gamma) for j in range(1, k))
    g = math.gcd(q, k)
    print(f'  k={k} q={q} identity holds: {ok}  gcd(q,k)={g}')

# --- count first-crossing words at length k by exact DP (integer arithmetic) ---
# word survives j<k iff W_j >= ceil(j gamma) (never crossing); crossing exactly at k means W_k < k gamma
# equivalently W_k = floor(k gamma) AND all prefixes admissible. Count by subset DP over (j, W).
def count_first_crossing(k):
    # dp[W] after j steps; boundary ceil(j gamma); at final step require total W_k = floor(k gamma)
    q = floor(k*gamma)
    dp = {0: 1}
    for j in range(1, k+1):
        mw = ceil(j*gamma - 1e-12) if j < k else q  # interior: cone boundary; final step handled separately
        nd = {}
        if j < k:
            for w, c in dp.items():
                for nw in (w, w+1):
                    if nw >= mw:
                        nd[nw] = nd.get(nw, 0) + c
        else:
            # final step: total must be exactly q (crossing happens AT k), but prefix constraint at k irrelevant since crossing
            for w, c in dp.items():
                for nw in (w, w+1):
                    if nw == q:
                        nd[nw] = nd.get(nw, 0) + c
        dp = nd
    return dp.get(q, 0)

print('\n--- count (30): first-crossing words vs (1/k)C(k,q) ---')
for k in sorted(set(lows[:8]) | {3,4,6,7,9,10,12,20}):
    if k < 3: continue
    q = floor(k*gamma)
    cnt = count_first_crossing(k)
    catalan = comb(k, q)//k if comb(k, q) % k == 0 else comb(k, q)/k
    exact = comb(k, q) % k == 0
    tag = 'LOWER-REC' if k in lows else ('upper-rec' if k in ups else 'not-record')
    print(f'  k={k:4d} q={q:4d} count={cnt:12d} (1/k)C(k,q)={catalan:15} match={cnt==catalan and exact}  [{tag}]')
