"""Verify: (1) strict==weak for record-type endpoints (A<q,B<p).
(2) count_above is quasi-polynomial in (A,B) for fixed slope -> no closed form.
(3) rational Catalan does NOT match our endpoints.
"""
from math import comb, gcd
from fractions import Fraction
import sys
sys.path.insert(0,'F:/.dev/math/scratch/cycle_lemma')
from ab_coords import count_above
from images import Kgen

def K_above(A,B,p,q):
    # count_above counts paths O->(A,B) staying strictly above qb=pa
    return count_above(A,B,p,q)

# (1) strict vs weak for record-type endpoints: use Kgen on T-walk
def strict_weak(k,d,s):
    p=d;q=k-d;n=k-1-s;h=d*(s+1)-2*k
    ks=Kgen(n,0,h,p,q,strict=True); kw=Kgen(n,0,h,p,q,strict=False)
    return ks,kw
print("=== strict vs weak for record endpoints (all s) ===")
for (k,d) in [(27,17),(46,29),(65,41)]:
    for s in range(3,11):
        ks,kw=strict_weak(k,d,s)
        flag='' if ks==kw else '  <-- DIFFER'
        print(f"  ({k},{d}) s={s}: strict={ks} weak={kw}{flag}")

# (3) rational Catalan comparison for record (27,17) s=3: p=17,q=10 in T-walk
# excursion Cat(p,q)=Cat(17,10)=(1/27)binom(27,17)
p,q=17,10
cat=Fraction(comb(p+q,p),p+q)
print(f"\nrational Catalan Cat({p},{q}) = {cat} = {float(cat):.4f}")
print(f"our C(23,15) for (27,17)s=3 = 51033  -- different object (meander, not excursion)")

# (2) quasi-polynomial check: fixed slope p/q=2/3, count_above(A,B) for grid
# show it's NOT a single polynomial/binomial - check second differences in A
print("\n=== quasi-polynomial spot check, slope 2/3 (p=2,q=3), B fixed ===")
for B in [4,5,6]:
    vals=[]
    for A in range(3,12):
        if 3*B-2*A<=0: continue
        vals.append((A,count_above(A,B,2,3)))
    print(f" B={B}: {vals}")
