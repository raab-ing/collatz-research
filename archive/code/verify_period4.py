# DEFINITIVE exact verification of period-4 [T2,T2,T1,T1] orbit in Q(rho)
# rho satisfies 4 rho^3 + 12 rho^2 + 39 rho + 4 = 0
#   => rho^3 = -1 - (39/4) rho - 3 rho^2
# profile ansatz: y_i[k] = (A_i + B_i k)(1/2)^k + C_i rho^k
# steps: Y0 -T2/D1-> Y1 -T2/D2-> Y2 -T1/D3-> Y3 -T1/D4-> Y0
from fractions import Fraction as F

# Q(rho) element = (c0, c1, c2) = c0 + c1 rho + c2 rho^2
def qadd(a,b): return tuple(x+y for x,y in zip(a,b))
def qsub(a,b): return tuple(x-y for x,y in zip(a,b))
def qmul(a,b):
    c=[F(0)]*5
    for i in range(3):
        for j in range(3):
            c[i+j]+=a[i]*b[j]
    # rho^3 = -1 - (39/4) rho - 3 rho^2
    r3=(F(-1), F(-39,4), F(-3))
    # rho^4 = rho*rho^3 = -rho -(39/4)rho^2 -3 rho^3
    #        = -rho -(39/4)rho^2 -3(-1 -(39/4)rho -3 rho^2)
    #        = 3 + (117/4 - 1) rho + (9 - 39/4) rho^2
    #        = 3 + (113/4) rho - (3/4) rho^2
    r4=(F(3), F(113,4), F(-3,4))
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
    M=[[F(0)]*3 for _ in range(3)]
    basis=[(F(1),F(0),F(0)),(F(0),F(1),F(0)),(F(0),F(0),F(1))]
    for j,bj in enumerate(basis):
        p=qmul(a,bj)
        for i in range(3):
            M[i][j]=p[i]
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

rstar=F(1,2)
def P(*triples):
    return [tuple(F(x) for x in t) for t in triples]

# exact coefficients identified by PSLQ at 65+ digits (period4_exact.py pipeline)
phases=[
    # phase 0
    P((F(1),F(2,9),F(1,18)),
      (F(8,9),F(7,36),F(1,18)),
      (F(0),F(-2,9),F(-1,18))),
    # phase 1
    P((F(29,27),F(4,27),F(2,27)),
      (F(49,36),F(2,9),F(1,9)),
      (F(-2,27),F(-4,27),F(-2,27))),
    # phase 2
    P((F(23,27),F(-2,27),F(2,27)),
      (F(17,9),F(1,9),F(2,9)),
      (F(4,27),F(2,27),F(-2,27))),
    # phase 3
    P((F(1),F(1,2),F(0)),
      (F(5,4),F(1,2),F(0)),
      (F(0),F(-1,2),F(0))),
]
Ds=[
    (F(3),F(3,4),F(0)),
    (F(79,24),F(5,6),F(1,6)),
    (F(22,9),F(8,9),F(4,9)),
    (F(17,8),F(1,2),F(-1,2)),
]
rhoel=(F(0),F(1),F(0))
def rk_embed(x): return (F(x),F(0),F(0))
def yval(ABC,k):
    A,B,C=ABC
    rk=F(rstar)**k
    rhok=(F(1),F(0),F(0))
    for _ in range(k): rhok=qmul(rhok,rhoel)
    t1=qadd(A,qscale(B,F(k)))
    return qadd(qmul(t1,rk_embed(rk)), qmul(C,rhok))
def T2row(y,k):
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
print('EXACT ORBIT VERIFICATION - period [T2,T2,T1,T1], rows k=0..15:')
allok=True
for i in range(4):
    yprev=lambda k,idx=i: yval(phases[idx],k)
    ynext=lambda k,idx=(i+1)%4: yval(phases[idx],k)
    Tkind=2 if i<2 else 1
    ok,mr=check_step(yprev,ynext,Ds[i],Tkind)
    print(f'  step {i} ({"T2" if Tkind==2 else "T1"}): residual max = {mr}  {"EXACT ZERO" if ok else "NONZERO"}')
    allok=allok and ok
print()
print('PRODUCT CHECK: D1*D2*D3*D4 vs 729/16:')
prod=qmul(qmul(Ds[0],Ds[1]),qmul(Ds[2],Ds[3]))
target=(F(729,16),F(0),F(0))
print('  product =',prod)
print('  target  =',target)
print('  match:',prod==target)
print()
print('PINNING CHECKS: A_i + C_i = 1 exactly:')
for i in range(4):
    A,B,C=phases[i]
    s=qadd(A,C)
    print(f'  phase{i}: A+C = {s}  (want (1,0,0))')
print()
print('OVERALL:', 'PERIOD-4 ORBIT EXACTLY VERIFIED' if allok else 'FAILED')
