"""Check p=1 (skip-free downward T-walk {-1,+q}) for closed forms.
Also test whether count_above for general (p,q) endpoints near (q,p) has
any determinantal structure by trying small Toeplitz determinants of binomials.
"""
from math import comb, gcd
from fractions import Fraction
import sys
sys.path.insert(0,'F:/.dev/math/scratch/cycle_lemma')
from images import Kgen, U

def Kstrict(n,h,p,q): return Kgen(n,0,h,p,q,strict=True)
def Kweak(n,h,p,q): return Kgen(n,0,h,p,q,strict=False)

print("=== p=1 skip-free T-walk {-1,+q}: does a closed form exist? ===")
for q in [2,3,4,5]:
    print(f"--- q={q} ---")
    for n in range(q+1, q+7):
        row=[]
        for h in range(1, 2*q+3):
            us=[u for u in range(n+1) if q*u-(n-u)==h]
            if not us: continue
            u=us[0]
            ks=Kstrict(n,h,1,q); kw=Kweak(n,h,1,q); Uc=U(n,0,h,1,q)
            row.append(f"h={h},u={u}:K={ks},W={kw},U={Uc}")
        if row: print(f"  n={n}: " + " | ".join(row))
