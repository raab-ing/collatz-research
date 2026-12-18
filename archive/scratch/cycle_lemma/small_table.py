"""Tabulate count_above(A,B,p,q) for small coprime p,q and endpoints above line."""
import sys
from math import gcd, comb
from fractions import Fraction
sys.path.insert(0, 'F:/.dev/math/scratch/cycle_lemma')
from ab_coords import count_above

def paths_total(A,B):
    return comb(A+B, A)

# For each coprime (p,q), endpoints (A,B) with qB-pA>0 (above line), small.
for (p,q) in [(1,2),(2,3),(1,3),(3,4),(2,5),(3,5),(4,5),(1,4),(4,7),(5,7),(3,7),(5,8)]:
    print(f"--- slope p/q = {p}/{q} ---")
    # endpoints on/near the line: try B = ceil(p*A/q)+delta for small A
    for A in range(1, 9):
        for B in range(1, 10):
            if q*B - p*A <= 0: continue
            if A+B > 12: continue
            n = count_above(A,B,p,q)
            tot = paths_total(A,B)
            if n==0: continue
            # clearance T=qB-pA
            T = q*B-p*A
            print(f"  (A,B)=({A},{B}) T={T}: N={n}  tot={tot}  N/tot={float(Fraction(n,tot)):.4f}  N*? ")
