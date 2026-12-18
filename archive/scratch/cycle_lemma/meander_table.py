"""Tabulate K_strict/K_weak for T-walk {-p,+q} 0->h in n steps.
Look for exact formulas: ratios to binom, determinants, rational-Catalan analogs.
"""
from math import comb, gcd
from fractions import Fraction
import sys
sys.path.insert(0,'F:/.dev/math/scratch/cycle_lemma')
from images import Kgen, U

def show(p,q,n,h):
    # need n,h consistent: h = q*u - p*(n-u) for some u in [0,n]
    # find u
    us=[u for u in range(n+1) if q*u-p*(n-u)==h]
    if not us:
        print(f"p={p} q={q} n={n} h={h}: unreachable"); return
    u=us[0]
    ks=Kgen(n,0,h,p,q,strict=True,bound=0)
    kw=Kgen(n,0,h,p,q,strict=False,bound=0)
    Uc=U(n,0,h,p,q)
    print(f"p={p} q={q} n={n} h={h} u={u}: strict={ks} weak={kw} U={Uc} binom(n,u)={comb(n,u)}")
    print(f"    strict/U={float(Fraction(ks,Uc)):.4f} weak/U={float(Fraction(kw,Uc)):.4f} strict*L/U_s?")

# our record cases in T-walk params: p=d,q=k-d; ups u=w0=p-2? no:
# ups(+q)=w0=d-2=p-2 ; downs(-p)=L-w0=q-s+1 ; n=L=p+q-s-1 ; h=T_end=d(s+1)-2k=p(s+1)-2(p+q)
def recT(k,d,s):
    p=d; q=k-d
    n=k-1-s
    h=d*(s+1)-2*k
    u=d-2  # ups of +q
    v=L_ = n-u
    return p,q,n,h,u,v

print("=== record T-walk params ===")
for (k,d) in [(27,17),(46,29),(149,94)]:
    for s in [3,4,5,6]:
        p,q,n,h,u,v=recT(k,d,s)
        ks=Kgen(n,0,h,p,q,strict=True)
        kw=Kgen(n,0,h,p,q,strict=False)
        Uc=U(n,0,h,p,q)
        print(f"({k},{d}) s={s}: p={p} q={q} n={n} h={h} u={u} v={v} strict={ks} weak={kw} U={Uc} s/U={float(Fraction(ks,Uc)):.5f}")

print("=== generic small (p,q,n,h) ===")
for (p,q) in [(2,3),(3,4),(2,5),(3,5),(4,5),(1,2),(3,7),(4,7),(5,8)]:
    for n in range(p+q, p+q+8):
        for h in range(1, 4*(p+q)):
            us=[u for u in range(n+1) if q*u-p*(n-u)==h]
            if not us: continue
            u=us[0]
            if u<0 or u>n: continue
            ks=Kgen(n,0,h,p,q,strict=True)
            kw=Kgen(n,0,h,p,q,strict=False)
            Uc=U(n,0,h,p,q)
            if ks==0: continue
            print(f"p={p} q={q} n={n} h={h} u={u}: strict={ks} weak={kw} U={Uc} binom={comb(n,u)}")
