"""Paths in (a,b) coords: steps (1,0)=stay-count, (0,1)=up-count.
Path from (0,0) to (A,B) staying strictly above line q*b = p*a  (slope p/q).
Equivalently T = q*b - p*a > 0.  This equals C(L,w0) with:
   A = L - w0 (stays), B = w0 (ups), p = d, q = k - d.
Check: q*B - p*A = (k-d)w0 - d(L-w0) = k w0 - L d = T_end.  Same T!
"""
import sys
from math import comb
from fractions import Fraction
sys.path.insert(0, 'F:/.dev/math/scratch/cycle_lemma')
from exact_dp import C_exact

def count_above(A, B, p, q):
    """# paths (1,0),(0,1) from (0,0) to (A,B) with q*b - p*a > 0 at every
    vertex after the start (a,b) != (0,0)... i.e. for all prefixes incl end.
    DP over a (0..A), tracking b? state (a,b): steps increase a or b.
    Constraint: q*b - p*a >= 1 for all visited (a,b) with a+b>=1."""
    # dp[(a,b)] too big; do DP by total steps n=a+b, dict of (a,b)->count
    # states: a in 0..A, b in 0..B, a+b<=A+B... but must end exactly (A,B).
    # reachable region: a<=A,b<=B.  iterate n=0..A+B
    from collections import defaultdict
    dp = {(0,0): 1}
    for n in range(0, A+B):
        nd = defaultdict(int)
        for (a,b),c in dp.items():
            # step (1,0): (a+1,b)
            if a+1<=A:
                na,nb=a+1,b
                if na+nb>=1 and q*nb - p*na >= 1:
                    nd[(na,nb)]+=c
            # step (0,1): (a,b+1)
            if b+1<=B:
                na,nb=a,b+1
                if q*nb - p*na >= 1:
                    nd[(na,nb)]+=c
        dp = nd
    return dp.get((A,B),0)

# verify equivalence with C_exact for a record case
(k,d,s) = (149,94,3)
L = k-1-s; w0 = d-2
A = L - w0; B = w0; p = d; q = k-d
print("A,B,p,q =", A,B,p,q, " T_end =", q*B-p*A)
c1 = C_exact(L, w0, d, k)
c2 = count_above(A,B,p,q)
print("C_exact =", c1)
print("count_above =", c2, " match:", c1==c2)

# smaller check
(k,d,s) = (27,17,3)
L=k-1-s; w0=d-2; A=L-w0; B=w0; p=d; q=k-d
print("small: A,B,p,q,T_end =",A,B,p,q,q*B-p*A)
print("C_exact=",C_exact(L,w0,d,k)," count_above=",count_above(A,B,p,q))
