"""sig_closedform.py — hunt for exact closed forms for C(L,w0).
Test: C vs binom(L,w0) ratios, cycle-lemma-type formulas, products.
"""
import math
from math import comb, gcd

def rat_ballot_dp(L,k,d,w0):
    dp={0:1}
    for t in range(1,L+1):
        nd={}
        for w,c in dp.items():
            for dw in (0,1):
                nw=w+dw
                if k*nw > t*d:
                    nd[nw]=nd.get(nw,0)+c
        dp=nd
    return dp.get(w0,0)

# small records
RECS=[(5,3),(8,5),(11,7),(19,12),(27,17),(46,29),(65,41)]
for k,d in RECS:
    for s in [3,4]:
        L=k-1-s; w0=d-2
        if L<=0 or w0<=0 or w0>L: continue
        C=rat_ballot_dp(L,k,d,w0)
        B=comb(L,w0)
        T=k*w0-L*d   # clearance* k? T_end = k*w0 - L*d  (>0)
        print(f"(k,d)=({k},{d}) s={s} L={L} w0={w0}: C={C}")
        print(f"    C/binom={C/B:.6f}  C*L/binom={C*L/B:.4f}  T_end=k*w0-Ld={T}")
        # candidate: C = T_end/(k*?)*binom?  C*? / binom
        for den_name,den in [('k',k),('d',d),('L',L),('w0',w0),('L-w0+1',L-w0+1),('k*L',k*L)]:
            pred=T/den*B
            if pred>0:
                print(f"      T/{den_name}*binom={pred:.3e}  C/pred={C/pred:.4f}")
        print()
