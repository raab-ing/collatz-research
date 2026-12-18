# DEFINITIVE exact verification of period-3 orbit in Q(rho)[k]
# rho satisfies 12 rho^3 + 76 rho^2 + 216 rho + 27 = 0
from fractions import Fraction as F

# Q(rho) element = (c0, c1, c2) = c0 + c1 rho + c2 rho^2
def qadd(a,b): return tuple(x+y for x,y in zip(a,b))
def qsub(a,b): return tuple(x-y for x,y in zip(a,b))
def qmul(a,b):
    # multiply then reduce rho^3, rho^4 using the cubic
    # rho^3 = -(76 rho^2 + 216 rho + 27)/12
    # rho^4 = rho*rho^3
    c=[F(0)]*5
    for i in range(3):
        for j in range(3):
            c[i+j]+=a[i]*b[j]
    # reduce c[4] rho^4 and c[3] rho^3
    # rho^4 = rho * rho^3 = rho*(-(76r2+216r+27)/12) = -(76 r3 + 216 r2 + 27 r)/12
    #       = -(76*(-(76r2+216r+27)/12) + 216 r2 + 27 r)/12
    #       = (76*(76r2+216r+27)/12 - 216r2 - 27r)/12
    #       = (5776 r2 + 16416 r + 2052)/144 - 18 r2 - (9/4) r
    #       = (5776/144 - 18) r2 + (16416/144 - 9/4) r + 2052/144
    #       = (40.111.. - 18) hmm keep fractions:
    # 5776/144 = 361/9 ; 361/9 - 18 = 361/9 - 162/9 = 199/9
    # 16416/144 = 114 ; 114 - 9/4 = (456-9)/4 = 447/4
    # 2052/144 = 171/12 = 57/4
    r4=(F(57,4), F(447,4), F(199,9))
    # rho^3 = -(27 + 216 rho + 76 rho^2)/12
    r3=(F(-27,12), F(-216,12), F(-76,12))
    out=[F(0),F(0),F(0)]
    for i in range(3):
        out[i]+=c[i]
    for i,cf in [(3,c[3]),(4,c[4])]:
        rr = r3 if i==3 else r4
        for j in range(3):
            out[j]+=cf*rr[j]
    return tuple(out)
def qscale(a,f): return tuple(x*f for x in a)
def qinv(a):
    # solve (a0+a1 r+a2 r^2)(x0+x1 r+x2 r^2)=1 via linear algebra mod the cubic
    # multiplication matrix approach: represent as 3x3 linear system
    import itertools
    # build equations for product = (1,0,0)
    # do it by solving numerically-symbolically: use sympy-free Gaussian elim on Fractions
    M=[[F(0)]*3 for _ in range(3)]
    # columns = images of basis under multiplication by a
    # col j = a * rho^j reduced
    basis=[(F(1),F(0),F(0)),(F(0),F(1),F(0)),(F(0),F(0),F(1))]
    for j,bj in enumerate(basis):
        p=qmul(a,bj)
        for i in range(3):
            M[i][j]=p[i]
    # solve M x = e0
    # Gaussian elimination
    A=[row[:]+[F(1) if i==0 else F(0)] for i,row in enumerate(M)]
    for col in range(3):
        piv=next(r for r in range(col,3) if A[r][col]!=0)
        A[col],A[piv]=A[piv],A[col]
        pv=A[col][col]
        A[col]=[x/pv for x in A[col]]
        for r in range(3):
            if r!=col and A[r][col]!=0:
                f=A[r][col]
                A[r]=[x-f*y for x,y in zip(A[r],A[col])]
    return tuple(A[i][3] for i in range(3))
def qdiv(a,b): return qmul(a,qinv(b))

# profile coefficients as Q(rho) elements: profile[k] = (A + B k) rstar^k + C rho^k
# represent profile as function of k symbolically — values at integer k
rstar=F(2,3)
# exact coefficients
def P(*triples):
    return [tuple(F(x) for x in t) for t in triples]
phases=[
    # (A, B, C) each = (c0,c1,c2) in Q(rho)
    P((F(628,625),F(96,625),F(112,5625)),
      (F(116,125),F(56,375),F(8,375)),
      (F(-3,625),F(-96,625),F(-112,5625))),
    P((F(652,625),F(84,625),F(32,625)),
      (F(148,125),F(68,375),F(8,125)),
      (F(-27,625),F(-84,625),F(-32,625))),
    P((F(116,125),F(-28,125),F(-32,375)),
      (F(34,25),F(-68,225),F(-8,75)),
      (F(9,125),F(28,125),F(32,375))),
]
Ds=[
    (F(10,3),F(5,9),F(0)),
    (F(18,5),F(49,45),F(4,15)),
    (F(7,3),F(-49,27),F(-4,9)),
]
def yval(ABC,k):
    A,B,C=ABC
    # (A + B k) rstar^k + C rho^k — CAREFUL: B k means coefficient B times k — 
    # profile = A rstar^k + B k rstar^k + C rho^k
    rk=F(rstar)**k
    # rho^k in Q(rho): compute by repeated multiplication
    rhok=(F(1),F(0),F(0))
    rhoel=(F(0),F(1),F(0))
    for _ in range(k): rhok=qmul(rhok,rhoel)
    t1=qscale(qadd(A,qscale(B,F(k))),1)  # (A + Bk) as Q(rho) — B is Q(rho) element, k integer
    # careful: B*k is qscale(B,k)
    t1=qadd(A,qscale(B,F(k)))
    return qadd(qmul(t1,(rk,F(0),F(0))), qmul(C,rhok))
# NOTE: rk as Q(rho) element is (rk,0,0) — rational embedded
def rk_embed(x): return (F(x),F(0),F(0))
def yval2(ABC,k):
    A,B,C=ABC
    rk=F(rstar)**k
    rhok=(F(1),F(0),F(0))
    rhoel=(F(0),F(1),F(0))
    for _ in range(k): rhok=qmul(rhok,rhoel)
    t1=qadd(A,qscale(B,F(k)))
    return qadd(qmul(t1,rk_embed(rk)), qmul(C,rhok))
# transport checks: step i: T(y_{i-1})/D_i = y_i at rows k=0..15
def T2row(y,k):
    # rows k>=1: 2y[k]+y[k+1]+y[k-1]; row0: 2y[0]+y[1]
    if k==0: return qadd(qscale(y(0),2),y(1))
    return qadd(qadd(qscale(y(k),2),y(k+1)),y(k-1))
def T1row(y,k):
    return qadd(y(k),y(k+1))
def check_step(yin,yout,D,Tkind,K=16):
    maxres=None;ok=True
    for k in range(K):
        lhs=T2row(yin,k) if Tkind==2 else T1row(yin,k)
        rhs=qmul(yout(k),D)
        diff=qsub(lhs,rhs)
        m=max(abs(x) for x in diff)
        if maxres is None or m>maxres: maxres=m
        if m!=0: ok=False
    return ok,maxres
print('EXACT ORBIT VERIFICATION — period [T2,T2,T1], rows k=0..15:')
allok=True
for i in range(3):
    yprev=lambda k,idx=i: yval2(phases[idx],k)
    ynext=lambda k,idx=(i+1)%3: yval2(phases[idx],k)
    Tkind=2 if i<2 else 1
    ok,mr=check_step(yprev,ynext,Ds[i],Tkind)
    print(f'  step {i} ({"T2" if Tkind==2 else "T1"}): residual max = {mr}  {"EXACT ZERO" if ok else "NONZERO"}')
    allok=allok and ok
print()
print('PRODUCT CHECK: D1*D2*D3 vs 3125/108:')
prod=qmul(qmul(Ds[0],Ds[1]),Ds[2])
target=(F(3125,108),F(0),F(0))
print('  product =',prod)
print('  target  =',target)
print('  match:',prod==target)
print()
print('PINNING CHECKS: A_i + C_i = 1 exactly:')
for i in range(3):
    A,B,C=phases[i]
    s=qadd(A,C)
    print(f'  phase{i}: A+C = {s}  (want (1,0,0))')
print()
print('OVERALL:', 'PERIOD-3 ORBIT EXACTLY VERIFIED' if allok else 'FAILED')
