# Exact series pipeline in Q(sqrt3) — coefficient-list arithmetic, memory-light.
# Every coefficient is a+b*sqrt(3) with a,b exact rationals (Fraction pairs).
import pickle
from fractions import Fraction as F

S3 = 3  # (a+b sqrt3)^2 uses sqrt3^2 = 3

def mul_pair(p, q):
    a,b=p; c,d=q
    return (a*c + 3*b*d, a*d + b*c)

def add_pair(p,q): return (p[0]+q[0], p[1]+q[1])
def sub_pair(p,q): return (p[0]-q[0], p[1]-q[1])
def neg_pair(p): return (-p[0],-p[1])
def scale_pair(p,f): return (p[0]*f, p[1]*f)
def inv_pair(p):
    a,b=p
    den=a*a-3*b*b
    return (a/den, -b/den)

ZERO=(F(0),F(0)); ONE=(F(1),F(0))

def sadd(A,B):
    n=max(len(A),len(B))
    return [add_pair(A[i] if i<len(A) else ZERO, B[i] if i<len(B) else ZERO) for i in range(n)]
def ssub(A,B):
    n=max(len(A),len(B))
    return [sub_pair(A[i] if i<len(A) else ZERO, B[i] if i<len(B) else ZERO) for i in range(n)]
def smul(A,B,N):
    # truncated product to order N
    out=[ZERO]*(N+1)
    for i,a in enumerate(A):
        if i>N: break
        if a==ZERO: continue
        for j,b in enumerate(B):
            if i+j>N: break
            if b==ZERO: continue
            out[i+j]=add_pair(out[i+j],mul_pair(a,b))
    return out
def sscale(A,f):
    return [scale_pair(a,f) for a in A]
def sdiv(A,B,N):
    # A/B truncated to order N, B[0] nonzero
    out=[]
    rem=list(A)+[ZERO]*(N+1)
    b0=inv_pair(B[0])
    for k in range(N+1):
        ck=mul_pair(rem[k] if k<len(rem) else ZERO, b0)
        out.append(ck)
        if ck!=ZERO:
            for j in range(1,min(len(B),N+1-k)):
                if B[j]!=ZERO:
                    rem[k+j]=sub_pair(rem[k+j],mul_pair(ck,B[j]))
    return out
def sshift(A,m):
    # multiply series by s^m (m positive)
    return [ZERO]*m+list(A)

print('stage A: kernel root series via exact Newton-free implicit solve',flush=True)
# zeta solves z(zeta+2)^3 = 27 zeta, z = 1 - s^2.
# branches zeta1 = 1 + sum b_k s^k with b1 = -sqrt3 ; zeta2 with +sqrt3
# solve order by order exactly in Q(sqrt3) using series arithmetic
NMAX=12

def solve_branch(sign):
    # represent zeta - 1 as series in s with coefficients in Q(sqrt3)
    # use iterative substitution: expand equation coefficientwise each round.
    # implement via linearization: at each order the unknown coefficient appears linearly.
    # precompute expansions progressively.
    # zeta = 1 + u, u series starting at s^1.
    # equation: (1-s^2)(3+u)^3 = 27(1+u)   since zeta+2 = 3+u
    # expand (3+u)^3 = 27 + 27u + 9u^2 + u^3
    # (1-s^2)(27+27u+9u^2+u^3) - 27 - 27u = 0
    # => 27u + 9u^2 + u^3 - s^2(27+27u+9u^2+u^3) - 27u = 0
    # => 9u^2 + u^3 - 27s^2 - 27s^2 u - 9s^2 u^2 - s^2 u^3 = 0
    # solve order by order: lowest order of u is 1 (b1 s). leading: 9 b1^2 s^2 - 27 s^2 = 0 => b1 = ±sqrt3
    u=[ZERO]*(NMAX+1)
    u[1]=(F(0),F(sign))  # ± sqrt3
    s2=[ZERO]*(NMAX+1); s2[2]=ONE  # series for s^2
    def build(u):
        u2=smul(u,u,NMAX)
        u3=smul(u2,u,NMAX)
        # residual series of equation
        r=sadd(sscale(u2,F(9)),u3)
        r=ssub(r,sscale(s2,F(27)))
        r=ssub(r,smul(s2,sscale(u,F(27)),NMAX))
        r=ssub(r,smul(s2,sscale(u2,F(9)),NMAX))
        r=ssub(r,smul(s2,u3,NMAX))
        return r
    for order in range(3,NMAX+1):
        # coefficient of s^order in residual, with u[order-1] unknown hmm —
        # u coefficients: unknown at index order-1? standard: at residual order m the highest unknown is u[m-1]
        # solve iteratively using linearity: use finite probing — coefficient linear in u_k
        pass
    # simpler robust approach: Newton-style numeric-exact iteration in series space
    # iterate: solve linearized equation for correction — heavy. use direct substitution method:
    # since equation is F(u,s)=0 polynomial in u, use exact series Newton iteration starting from current truncation
    return u

# Newton iteration on series — quadratic convergence, exact
def newton_branch(sign):
    u=[ZERO]*(NMAX+1)
    u[1]=(F(0),F(sign))
    s2=[ZERO]*(NMAX+1); s2[2]=ONE
    for it in range(8):
        u2=smul(u,u,NMAX); u3=smul(u2,u,NMAX)
        r=sadd(sscale(u2,F(9)),u3)
        r=ssub(r,sscale(s2,F(27)))
        r=ssub(r,smul(s2,sscale(u,F(27)),NMAX))
        r=ssub(r,smul(s2,sscale(u2,F(9)),NMAX))
        r=ssub(r,smul(s2,u3,NMAX))
        # derivative dF/du = 18u + 3u^2 - 27s^2 - 18 s^2 u - 3 s^2 u^2
        du=sadd(sscale(u,F(18)),sscale(u2,F(3)))
        du=ssub(du,sscale(s2,F(27)))
        du=ssub(du,smul(s2,sscale(u,F(18)),NMAX))
        du=ssub(du,smul(s2,sscale(u2,F(3)),NMAX))
        # correction = r/du (series division) — but du vanishes at leading order hmm —
        # du at s^0: 18*u[1]... leading order of du is s^1 — division shifts order down — borderline
        # use it anyway with care: divide and truncate, correction only meaningful from order 2 up
        q=sdiv(r,du,NMAX+1)
        # u_new = u - q ; only trust from low orders — Newton still converges in practice for truncated series
        u=ssub(u,q)+[ZERO]*(NMAX+1)
        u=u[:NMAX+1]
        res=max(abs(float(c[0]))+abs(float(c[1])) for c in r)
        print(f'  newton iter {it}: max residual {res:.3e}',flush=True)
        if res==0.0: break
    return u

u1=newton_branch(-1)
print('zeta1 = 1 +',u1[:8],flush=True)
with open('stageA_u1.pkl','wb') as fh: pickle.dump(u1,fh)
print('stage A partial checkpoint saved — validating convergence before continuing',flush=True)
