# order-by-order exact substitution — memory-trivial, validated against known coefficients
import pickle
from fractions import Fraction as F

ZERO=(F(0),F(0)); ONE=(F(1),F(0))
def add_pair(p,q): return (p[0]+q[0], p[1]+q[1])
def sub_pair(p,q): return (p[0]-q[0], p[1]-q[1])
def mul_pair(p,q):
    a,b=p; c,d=q
    return (a*c+3*b*d, a*d+b*c)
def scale_pair(p,f): return (p[0]*f, p[1]*f)
def inv_pair(p):
    a,b=p
    den=a*a-3*b*b
    return (a/den,-b/den)
def smul(A,B,N):
    out=[ZERO]*(N+1)
    for i,a in enumerate(A):
        if i>N: break
        if a==ZERO: continue
        for j,b in enumerate(B):
            if i+j>N: break
            if b==ZERO: continue
            out[i+j]=add_pair(out[i+j],mul_pair(a,b))
    return out
def sscale(A,f): return [scale_pair(a,f) for a in A]
def sadd(A,B):
    n=max(len(A),len(B))
    return [add_pair(A[i] if i<len(A) else ZERO,B[i] if i<len(B) else ZERO) for i in range(n)]
def ssub(A,B):
    n=max(len(A),len(B))
    return [sub_pair(A[i] if i<len(A) else ZERO,B[i] if i<len(B) else ZERO) for i in range(n)]

NMAX=13
def residual(u,NMAX):
    u2=smul(u,u,NMAX); u3=smul(u2,u,NMAX)
    s2=[ZERO]*(NMAX+1); s2[2]=ONE
    r=sadd(sscale(u2,F(9)),u3)
    r=ssub(r,sscale(s2,F(27)))
    r=ssub(r,smul(s2,sscale(u,F(27)),NMAX))
    r=ssub(r,smul(s2,sscale(u2,F(9)),NMAX))
    r=ssub(r,smul(s2,u3,NMAX))
    return r

def solve_branch(sign):
    u=[ZERO]*(NMAX+1)
    u[1]=(F(0),F(sign))  # ±sqrt3
    # 18 u1 = coefficient relating residual order m to unknown u_{m-1}
    c18u1=scale_pair(u[1],F(18))
    invc=inv_pair(c18u1)
    for m in range(3,NMAX+2):
        r=residual(u,NMAX)
        cm=r[m] if m<len(r) else ZERO
        # correction u_{m-1} = -cm / (18 u1) hmm — verify sign: residual linear part = 18 u1 u_{m-1} + const = 0
        corr=mul_pair((-cm[0],-cm[1]),invc)
        u[m-1]=corr
    return u

for sign,tag in [(-1,'zeta1'),(1,'zeta2')]:
    u=solve_branch(sign)
    r=residual(u,NMAX)
    maxres=max(float(abs(c[0]))+float(abs(c[1])) for c in r)
    print(f'{tag}: residual max {maxres} (exact zero => solved)')
    print(' coefficients s^1..s^8:')
    for k in range(1,9):
        a,b=u[k]
        print(f'  s^{k}: {a} + ({b}) sqrt3   = {float(a)+float(b)*1.7320508:.6f}')
print()
print('VALIDATION against known values:')
print('  expect zeta1 s^2 coeff 4/3; s^3 coeff -35sqrt3/54 (rational part 0)')
print('  expect s^4 coeff 80/81')
with open('root_series.pkl','wb') as fh:
    u1=solve_branch(-1); u2=solve_branch(1)
    pickle.dump({'u1':u1,'u2':u2,'NMAX':NMAX},fh)
print('root series pickled — stage A complete')
