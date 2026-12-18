import math
from math import comb, gcd

# Rational-boundary ballot count: {0,+1} paths (t,w), t=1..L, stay kw>td, end (L,w0)
# = ballotPosWeight with boundary replaced by rational slope d/k (valid for L<=k by Lemma BC)
def rat_ballot(L,k,d,w0):
    dp={0:1}
    for t in range(1,L+1):
        nd={}
        for w,c in dp.items():
            for dw in (0,1):
                nw=w+dw
                if k*nw > t*d:   # kw > td strict
                    nd[nw]=nd.get(nw,0)+c
        dp=nd
    return dp.get(w0,0)

# candidate: rational meander/ballot formula. Try the "cycle lemma" guess:
# For steps staying above slope d/k, count ~ (k*w0 - L*d)/(L) * comb? test ratios
def test(k,d,L,w0):
    C=rat_ballot(L,k,d,w0)
    tot=comb(L,w0)
    clearance=k*w0-L*d   # = h_L = T_end >0
    print(f"(k,d)=({k},{d}) L={L} w0={w0}: C={C}, comb={tot}, C/comb={C/tot:.6f}, clearance={clearance}")
    # candidate formulas for C:
    # (a) cycle lemma: C = (clearance)/(L+? ) * comb(L,w0)? 
    for denom_name,denom in [("L",L),("L+1",L+1),("w0+1",w0+1),("L-w0+1",L-w0+1)]:
        pred=clearance/denom*tot
        print(f"    clearance/{denom_name}*comb = {pred:.2f}  ratio C/pred={C/pred if pred else 0:.4f}")
    # rational Catalan style: (k*w0-L*d)/(k*L?) 
    print()

# small record-like (k,d): use actual small convergents of rho
# rho=log_3(2)=0.6309297535...; convergents:
tests=[(5,3),(8,5),(11,7),(19,12),(30,19),(49,31),(79,50),(128,81)]
for k,d in tests:
    # pick L=k-4 (s=3 -> L=k-1-3=k-4), w0=d-2
    L=k-4; w0=d-2
    if L>0 and w0>0:
        test(k,d,L,w0)
