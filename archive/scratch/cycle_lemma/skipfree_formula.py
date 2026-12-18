"""Test finite image-series formula for skip-free down-step walk {-1,+q}:
Conjecture: K_weak(n,0->h) = sum_{j>=0} (-1)^j U(n, -j*(p+q) -> h)  [p=1]
More generally images at -j*M for period M; find M and sign pattern.
"""
from math import comb
from fractions import Fraction
import sys
sys.path.insert(0,'F:/.dev/math/scratch/cycle_lemma')
from images import Kgen, U

def Kstrict(n,h,p,q): return Kgen(n,0,h,p,q,strict=True)
def Kweak(n,h,p,q): return Kgen(n,0,h,p,q,strict=False)

def img_series(n,h,p,q,M,signmode='alt',startj=0):
    s=0
    for j in range(0,40):
        y=-j*M
        u=U(n,y,h,p,q)
        if signmode=='alt': sign=(-1)**j
        else: sign=1
        s+=sign*u
        if u==0 and j> n+2: break
    return s

print("=== p=1: test K_weak = sum_j (-1)^j U(n,-j*(q+1)->h) ===")
fails=0; tot=0
for q in range(2,8):
    for n in range(2, 4*q+12):
        for h in range(1, 3*q+4):
            us=[u for u in range(n+1) if q*u-(n-u)==h]
            if not us: continue
            kw=Kweak(n,h,1,q)
            pred=img_series(n,h,1,q,q+1,'alt')
            tot+=1
            if pred!=kw:
                fails+=1
                if fails<15: print(f"  MISMATCH q={q} n={n} h={h}: weak={kw} pred={pred}")
print(f"p=1 weak: {tot-fails}/{tot} match")

print("=== p=1: strict version? ===")
fails=0; tot=0
for q in range(2,8):
    for n in range(2, 4*q+12):
        for h in range(1, 3*q+4):
            us=[u for u in range(n+1) if q*u-(n-u)==h]
            if not us: continue
            ks=Kstrict(n,h,1,q)
            pred=img_series(n,h,1,q,q+1,'alt')
            tot+=1
            if pred!=ks:
                fails+=1
                if fails<15: print(f"  MISMATCH q={q} n={n} h={h}: strict={ks} pred={pred}")
print(f"p=1 strict: {tot-fails}/{tot} match")

print("=== try other periods M for p=1 strict ===")
for M in [q, q+1, 2*q+1, q+2]:
    fails=0;tot=0
    for q in range(2,6):
        for n in range(2, 3*q+10):
            for h in range(1, 2*q+3):
                us=[u for u in range(n+1) if q*u-(n-u)==h]
                if not us: continue
                ks=Kstrict(n,h,1,q)
                pred=img_series(n,h,1,q,M,'alt')
                tot+=1
                if pred!=ks: fails+=1
    print(f"  M={M}: {tot-fails}/{tot}")
