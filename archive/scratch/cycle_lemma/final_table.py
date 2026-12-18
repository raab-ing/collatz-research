"""Final summary table: C(L,w0), survival, candidate formulas, for records."""
import sys, math
from fractions import Fraction
from math import comb
sys.path.insert(0,'F:/.dev/math/scratch/cycle_lemma')
from exact_dp import C_exact

def row(k,d,s):
    L=k-1-s; w0=d-2
    C=C_exact(L,w0,d,k); B=comb(L,w0)
    surv=Fraction(C,B)
    T_end=d*(s+1)-2*k
    # (a,b) coords
    A=L-w0; Bp=w0; p=d; q=k-d
    # candidates
    naive=Fraction(T_end,L)              # cycle-lemma naive survival
    # rational ballot-ish: clearance in w = w0 - floor(L*d/k)
    clear=w0-(L*d)//k
    return dict(k=k,d=d,s=s,L=L,w0=w0,A=A,B=B,p=p,q=q,T_end=T_end,C=C,Binom=B,
                surv=surv,survL=float(surv*L),naive=float(naive),
                naive_over= float(surv)/float(naive) if naive else None,
                clear=clear)

recs=[(27,17),(46,29),(65,41),(149,94),(233,147)]
print(f"{'rec':>10} {'s':>3} {'L':>4} {'w0':>4} {'A':>4} {'B':>4} {'T_end':>6} | {'surv':>10} {'surv*L':>8} {'T_end/L':>8} {'surv/(T/L)':>10}")
for (k,d) in recs:
    for s in [3,4,5,6,7,8]:
        r=row(k,d,s)
        print(f"({k},{d}) {r['s']:>3} {r['L']:>4} {r['w0']:>4} {r['A']:>4} {r['B']:>4} {r['T_end']:>6} | {float(r['surv']):.3e} {r['survL']:>8.4f} {r['naive']:>8.4f} {r['naive_over']:>10.5f}")
    print()
