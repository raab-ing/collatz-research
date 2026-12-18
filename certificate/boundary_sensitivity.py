"""T3 scoping: boundary-shift sensitivity, corrected DP (threshold on destination states)."""
import numpy as np, math
from collections import defaultdict
RHO = 1.0/math.log2(3.0)
MU = 2.0**(-RHO*math.log2(RHO)-(1-RHO)*math.log2(1-RHO))

def pinned_count(L, w0, shift):
    dp = defaultdict(int)
    dp[1] = 1
    for t in range(2, L+1):
        nd = defaultdict(int)
        for h,c in dp.items():
            nd[h] += c
            if h+1 <= w0: nd[h+1] += c
        thr = math.floor(t*RHO - shift)+1
        dp = defaultdict(int, {h:c for h,c in nd.items() if h >= thr})
    return dp.get(w0, 0)

# cross-check vs brute force
def brute(L,w0,shift=0.0):
    cnt=0
    for mask in range(2**L):
        w=0; ok=True; pos=[]
        for t in range(1,L+1):
            if mask>>(t-1)&1: w+=1
            pos.append(w)
            if w < math.floor(t*RHO-shift)+1:
                ok=False; break
        if ok and pos[-1]==w0: cnt+=1
    return cnt
print('cross-check small:', [(L,w0,brute(L,w0),pinned_count(L,w0,0.0)) for L,w0 in [(6,5),(8,6),(10,7)]])

print()
print('normalized q = count L^1.5/mu^L vs shift at three lengths:')
print('(endpoint tracks record-like clearance: w0 = floor(L rho)+2)')
for shift in [-0.5,0.0,0.5,1.0]:
    row=[]
    for L in [60,120,240]:
        w0 = math.floor(L*RHO)+2
        c = pinned_count(L,w0,shift)
        row.append(c*L**1.5/MU**L if c else 0)
    print(f'shift={shift:+.1f}: q60={row[0]:.4f} q120={row[1]:.4f} q240={row[2]:.4f}   drift120-240={row[2]-row[1]:+.4f}')
