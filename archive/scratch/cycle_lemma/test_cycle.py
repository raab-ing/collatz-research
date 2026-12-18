"""Test candidate exact formulas for C(L,w0) at certificate records."""
import math, sys
from fractions import Fraction
from math import comb
sys.path.insert(0, 'F:/.dev/math')
sys.path.insert(0, 'F:/.dev/math/scratch/cycle_lemma')
from exact_dp import C_exact, record_list

def analyze(k, d, smax=10):
    print(f"=== record (k,d)=({k},{d}) ===")
    for s in range(3, smax + 1):
        L = k - 1 - s
        w0 = d - 2
        C = C_exact(L, w0, d, k)
        B = comb(L, w0)
        surv = Fraction(C, B)
        T_end = k * w0 - L * d   # = d(s+1)-2k
        # candidate 1: cycle-lemma naive  C ?= (T_end/L)*binom
        cand1 = Fraction(T_end, L)
        # candidate: survival ~ U_s/L ; print L*surv
        print(f" s={s}: L={L} w0={w0} T_end={T_end}")
        print(f"    C={C}")
        print(f"    binom={B}")
        print(f"    surv=C/binom={float(surv):.10e}  exact={surv}")
        print(f"    surv*L={float(surv*L):.6f}   T_end/L={float(cand1):.6f}  ratio surv/(T_end/L)={float(surv/cand1):.6f}")
        print(f"    (T_end/L)*binom integer? {(T_end*B)%L==0}  cand1*C diff: {C - cand1*B}")

for rec in [(27,17),(46,29),(65,41),(149,94),(233,147)]:
    analyze(*rec, smax=10)
