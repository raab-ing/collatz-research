"""T-walk: steps {-p (down/stay), +q (up)}, start 0, stay >0 (T_t>=1), end h.
n steps with u up-steps. Unconstrained count U_n(x->y): sequences of n steps
(u' ups of +q, n-u' downs of -p) with q*u' - p*(n-u') = y-x.
=> u' = (y-x+p*n)/(p+q).  U = binom(n,u').
Killed count K: DP.
"""
from math import comb, gcd
from fractions import Fraction

def U(n, x, y, p, q):
    """unconstrained # sequences of n steps {-p,+q} taking x to y."""
    num = y - x + p * n
    den = p + q
    if num % den: return 0
    u = num // den
    if u < 0 or u > n: return 0
    return comb(n, u)

def K(n, x, y, p, q):
    """# paths x->y in n steps staying >0 (positions 1..n all >=1; x may be 0).
    DP over height. heights bounded."""
    # reachable heights: y-x = q*u - p*(n-u); u in 0..n -> height range
    # do dict DP
    dp = {x: 1}
    for t in range(n):
        nd = {}
        for h, c in dp.items():
            # down -p -> h-p must be >=1 (after step)
            if h - p >= 1:
                nd[h-p] = nd.get(h-p,0)+c
            # up +q -> h+q >=1 always if h>=... h+q>=1 yes if h>=1-q; h>=1 so ok
            nd[h+q] = nd.get(h+q,0)+c
        dp = nd
    return dp.get(y,0)

# test on our (a,b) cases: (A,B,p,q) -> T-walk n=A+B, ups=B(+q), downs=A(-p), h=qB-pA
def Tcase(A,B,p,q):
    n=A+B; x=0; y=q*B-p*A; ups=B
    return n,x,y,p,q,ups

# small examples: enumerate K and compare with candidate alternating sums
def show(p,q,A,B):
    n,x,y,_,_,ups=Tcase(A,B,p,q)
    k=K(n,x,y,p,q)
    u_un=U(n,x,y,p,q)
    print(f"p={p} q={q} A={A} B={B}: n={n} h={y} ups={ups} K={k} U={u_un} ratio={float(Fraction(k,u_un)) if u_un else '-'}")
    # candidate: K = sum_j (-1)^j U(n, x-> y + j*M) for some period M
    # find M: try M = p+q? and reflected variants
    for M in [p+q, 2*(p+q), p+q+2, 2*p+2*q]:
        s=0
        for j in range(-3,4):
            term=U(n, x, y + j*M, p, q)
            if term: s += ((-1)**j)*term
        print(f"    alt U(y+j*{M}): {s}  match={s==k}")
    # also try reflection form: U(n, -x -> y) variants and two-term
    # K ?= U(n, x->y) - U(n, x'->y) where x' reflected
    # solve: find x' such that U(n,x'->y) = u_un - k  (single reflection)
    diff = u_un - k
    print(f"    U-K = {diff}")
    for xp in range(-30,31):
        if U(n,xp,y,p,q)==diff:
            print(f"      single-reflection start x'={xp} works (U(n,{xp}->{y})={diff})")

show(2,3,4,3)
show(2,3,3,3)
show(2,3,5,4)
show(3,4,5,6)
show(1,2,2,3)
show(3,5,4,5)
