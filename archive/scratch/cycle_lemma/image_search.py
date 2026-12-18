"""Search for image-series formula for killed walk {-p,+q} staying >0.
Hypothesis: K(n,0->h) = sum_j (-1)^j U(n, 0 -> sigma_j(h)) for images sigma_j.
Try forms: images at h + j*P (translation series) and -h + j*P (reflected).
"""
from math import comb
from fractions import Fraction
import sys
sys.path.insert(0,'F:/.dev/math/scratch/cycle_lemma')
from images import Kgen, U

def Kstrict(n,h,p,q):
    return Kgen(n,0,h,p,q,strict=True)

def test_series(p,q,n,h,P,form):
    """form 'trans': images h+jP with sign (-1)^j? or all +?
       form 'refl': images -h+jP alternating."""
    s=0
    terms=[]
    for j in range(-6,7):
        if form=='trans':
            y=h+j*P; sign=(-1)**j
        elif form=='refl':
            y=(-h if j%2==0 else h)+ (j//2)*P  # crude
            sign=(-1)**(j//2) if j>=0 else (-1)**((-j)//2)
        u=U(n,0,y,p,q)
        if u:
            s+=sign*u; terms.append((j,y,u,sign))
    return s,terms

# gather cases
cases=[(2,3,6,3),(2,3,6,8),(2,3,7,1),(2,3,7,6),(3,4,9,1),(3,4,9,8),(1,2,5,4),(2,5,9,10),(3,5,9,13),(4,5,9,14)]
for (p,q,n,h) in cases:
    ks=Kstrict(n,h,p,q); Uc=U(n,0,h,p,q)
    print(f"=== p={p} q={q} n={n} h={h}: K={ks} U={Uc} ===")
    # try periods P = p+q, p, q, 2(p+q), and reflected start images
    for P in [p+q, p, q, 2*(p+q), p+2*q, 2*p+q]:
        # translation series: sum_j (-1)^j U(0->h+jP)? and sum_j U(0->h+jP)-U(0->-h+jP)
        s1=sum(((-1)**j)*U(n,0,h+j*P,p,q) for j in range(-8,9))
        s2=sum(U(n,0,h+j*P,p,q)-U(n,0,-h+j*P,p,q) for j in range(-8,9))
        s3=sum(((-1)**j)*(U(n,0,h+j*P,p,q)-U(n,0,-h+j*P,p,q)) for j in range(-8,9))
        marks=[]
        if s1==ks: marks.append('ALTTRANS')
        if s2==ks: marks.append('REFL')
        if s3==ks: marks.append('ALTREFL')
        if marks: print(f"   P={P}: {marks} s1={s1} s2={s2} s3={s3}")
