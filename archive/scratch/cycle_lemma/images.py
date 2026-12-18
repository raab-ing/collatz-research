"""Find the image structure for killed walk {-p,+q} staying >0 / >=0.
K_strict(0->h,n): all intermediate heights >=1.
K_weak(0->h,n): all intermediate heights >=0 (excursion-style).
Unconstrained U(n,x->y). Look for K = alternating sum over image starts.
"""
from math import comb
from fractions import Fraction

def U(n, x, y, p, q):
    num = y - x + p * n
    den = p + q
    if num % den: return 0
    u = num // den
    if u < 0 or u > n: return 0
    return comb(n, u)

def Kgen(n, x, y, p, q, strict=True, bound=0):
    """paths x->y in n steps, all intermediate heights >bound if strict else >=bound.
    Here boundary is 0: strict means heights>=1, weak means >=0."""
    dp = {x:1}
    lo = 1 if strict else 0
    for t in range(n):
        nd={}
        for h,c in dp.items():
            for s in (-p, q):
                nh=h+s
                if nh>=lo:
                    nd[nh]=nd.get(nh,0)+c
        dp=nd
    return dp.get(y,0)

# rational Catalan check: excursion p=2,q=3, n=5, u=2 ups(+3), v=3 downs(-2), h=0
# weak (>=0) ending 0:
for (p,q) in [(2,3),(3,4),(2,5),(3,5),(4,5),(1,2),(5,7)]:
    n=p+q; u=p; v=q  # ups of +q: u; downs -p: v ; sum q*u - p*v = qp - pq =0
    # wait: ups +q count u, downs -p count v, displacement q*u-p*v=0 -> u=p*t? 
    # q*u = p*v -> u/v = p/q -> u=p, v=q for t=1: q*p - p*q=0 yes
    kw = Kgen(n,0,0,p,q,strict=False,bound=0)
    ks = Kgen(n,0,0,p,q,strict=True,bound=0)
    cat = Fraction(comb(p+q,p), p+q)
    print(f"p={p} q={q} excursion n={n}: weak(>=0)={kw} strict(>0, can't end 0)={ks} rationalCat={cat} float={float(cat)}")
