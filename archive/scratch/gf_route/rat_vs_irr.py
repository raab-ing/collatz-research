"""Compare irrational ballotPosWeight(L,w0) vs rational-boundary count at records.

Rational boundary (k,d): survive iff w_t*k > t*d for all t  <=>  w_t >= floor(t*d/k)+1.
Lemma BC predicts equality with ballotPosWeight(L,w0) for L <= k.

Also extract the pinned asymptotic of the RATIONAL count:
   M_k(L,w0) * L^1.5 / mu^L  vs clearance, checking k-convergence through records.
"""
import math, json
import numpy as np

rho = math.log(2)/math.log(3)
alpha = math.log2(3.0)
H2 = -rho*math.log2(rho) - (1-rho)*math.log2(1-rho)
mu = 2.0**H2
recs = [tuple(r) for r in json.load(open('scratch/gf_route/records.json'))]

def dp_boundary(L, slope_num, slope_den):
    """dp[w]=count of length-L paths staying w_t*slope_den > t*slope_num.
    Returns final dict."""
    dp = {0: 1}
    for t in range(1, L+1):
        # min w with w*den > t*num  <=>  w >= floor(t*num/den)+1
        mw = (t*slope_num)//slope_den + 1
        nd = {}
        for w, c in dp.items():
            if w >= mw:
                nd[w] = nd.get(w, 0) + c
            nw = w + 1
            if nw >= mw:
                nd[nw] = nd.get(nw, 0) + c
        dp = nd
    return dp

def dp_irr(L):
    return dp_boundary(L, 1, 1)  # placeholder, use rho below

# irrational boundary via exact 3^w>2^t is equivalent to w>t*rho; use float floor
def minw_irr(t):
    return int(math.floor(t*rho)) + 1

def dp_irr2(L):
    dp = {0:1}
    for t in range(1,L+1):
        mw = minw_irr(t)
        nd={}
        for w,c in dp.items():
            if w>=mw: nd[w]=nd.get(w,0)+c
            nw=w+1
            if nw>=mw: nd[nw]=nd.get(nw,0)+c
        dp=nd
    return dp

# --- verify Lemma BC at record (k,d)=(27,17): compare full tables for L<=k ---
for (k,d) in [(27,17),(46,29),(65,41)]:
    mism = 0
    for L in range(1, k+1):
        di = dp_irr2(L)
        dr = dp_boundary(L, d, k)
        if di != dr:
            mism += 1
            if mism < 4:
                print(f'  k={k} L={L}: tables differ; irr={sum(di.values())} rat={sum(dr.values())}')
    print(f'record ({k},{d}): L=1..{k} mismatched lengths = {mism}')

# --- pinned asymptotic at records: M_k(L,w0)*L^1.5/mu^L ---
# record (k,d): Phi at L=k-1-s, w0=d-2 for s=3..~15
print('\n=== record pinned counts: y = C*L^1.5/mu^L ===')
for (k,d) in [(149,94),(233,147),(317,200),(401,253),(5755,3631)]:
    if k > 5000 and k != 5755: continue
    print(f'-- record (k={k},d={d}), d/k={d/k:.9f}')
    for s in [3,5,8,12,20]:
        L = k-1-s
        w0 = d-2
        if L < 1: continue
        dr = dp_boundary(L, d, k)
        c = dr.get(w0, 0)
        if c == 0:
            print(f'   s={s} L={L} w0={w0}: C=0')
            continue
        xrat = (k*w0 - L*d)/k          # T_L/k = rational clearance ~ x_s
        xirr = w0 - L*rho              # irrational clearance
        y = c * (L**1.5) / (mu**L)
        print(f'   s={s:2d} L={L:5d} w0={w0:5d} C={c:.4e}  y={y:9.4f}  xrat={xrat:.4f} xirr={xirr:.4f}')
