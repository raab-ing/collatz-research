"""For p=1 T-walk {-1,+q} (Lukasiewicz-type steps >=-1): hunt exact formulas.
Test: K_strict ?= f(h,n,u)*binom(n,u); K_weak similarly.
Also test the 'cycle lemma' candidate (h/n)*binom and ((h+1)/(n+1))*binom(n+1,u)-type.
"""
from math import comb
from fractions import Fraction
import sys
sys.path.insert(0,'F:/.dev/math/scratch/cycle_lemma')
from images import Kgen, U

def Kstrict(n,h,p,q): return Kgen(n,0,h,p,q,strict=True)
def Kweak(n,h,p,q): return Kgen(n,0,h,p,q,strict=False)

print("q=2 walk {-1,+2}: tabulate K vs candidate formulas")
print(" n  h  u | Kstr Kwk U  | (h/n)U ((h+1)/(n+1))*C(n+1,u) h/(qn)U")
for n in range(3,9):
    for h in range(1,10):
        us=[u for u in range(n+1) if 2*u-(n-u)==h]
        if not us: continue
        u=us[0]; ks=Kstrict(n,h,1,2); kw=Kweak(n,h,1,2); Uc=U(n,0,h,1,2)
        c1=Fraction(h,n)*Uc
        # Fuss-Catalan-like: (h+1)/(qn+1)*binom(qn+1? ) try (h+1)/(n+1)*binom(n+1,u)
        c2=Fraction(h+1,n+1)*comb(n+1,u)
        c3=Fraction(h,n)*comb(n,u)
        print(f"{n:2d} {h:2d} {u:2d} | {ks:3d} {kw:3d} {Uc:3d} | {float(c1):7.3f} {float(c2):8.3f} {float(c3):7.3f}   K/U={float(Fraction(ks,Uc)):.4f} Kw/U={float(Fraction(kw,Uc)):.4f}")
