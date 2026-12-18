# Exact b_p = (M^p)_{1,1} for period-4 [T2,T2,T1,T1] in Q(rho) arithmetic.
# rho^3 = -1 - (39/4) rho - 3 rho^2   (from 4rho^3+12rho^2+39rho+4=0)
# Elements: triples (c0,c1,c2) of Fractions = c0 + c1 rho + c2 rho^2.
# Orbit: Y_i[k] = (A_i + B_i k) 2^{-k} + C_i rho^k,  A_i,B_i,C_i in Q(rho).
# Linearized period map (from period4_monodromy.py):
#   per step i: dD = s0*d[0]+s1*d[1];  d <- (stencil_i(d) - Y_{i+1}*dD)/D_i
#   T2: s=(2,1), stencil out[0]=2d0+d1, out[k]=2dk+dk1+dk_1, out[N-1]=2dN+dN_1
#   T1: s=(1,1), stencil out[k]=dk+dk1 (k<N-1), out[N-1]=dN-1
# Steps order: [T2,T2,T1,T1].  Seed d[1]=1; b_p = d[1] after p periods.
from fractions import Fraction as Fr
import sys, time

N = int(sys.argv[2]) if len(sys.argv) > 2 else 120
PMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 400

# ---------- Q(rho) arithmetic ----------
R3 = (Fr(-1), Fr(-39, 4), Fr(-3))      # rho^3
R4 = (Fr(3), Fr(113, 4), Fr(-3, 4))    # rho^4 = 3 + 113/4 rho - 3/4 rho^2

def qadd(a, b): return (a[0]+b[0], a[1]+b[1], a[2]+b[2])
def qsub(a, b): return (a[0]-b[0], a[1]-b[1], a[2]-b[2])
def qneg(a):    return (-a[0], -a[1], -a[2])
def qscale(a, s): return (a[0]*s, a[1]*s, a[2]*s)   # s: Fraction

def qmul(a, b):
    a0,a1,a2=a; b0,b1,b2=b
    d0=a0*b0; d1=a0*b1+a1*b0; d2=a0*b2+a1*b1+a2*b0
    d3=a1*b2+a2*b1; d4=a2*b2
    # reduce d3 rho^3 + d4 rho^4
    return (d0 - d3 + 3*d4,
            d1 - Fr(39,4)*d3 + Fr(113,4)*d4,
            d2 - 3*d3 - Fr(3,4)*d4)

def qmul_rho(a):  # multiply by rho: a*rho = a0 r + a1 r^2 + a2 r^3
    a0,a1,a2=a
    # = a0 rho + a1 rho^2 + a2(-1 -39/4 rho -3 rho^2)
    return ( -a2, a0 - Fr(39,4)*a2, a1 - 3*a2 )

def qinv(a):
    # solve M_a e = (1,0,0); columns = a*1, a*rho, a*rho^2
    d0,d1,d2=a
    c0=(d0,d1,d2)
    c1=qmul_rho(a)
    c2=qmul_rho(c1)   # a*rho^2
    # matrix rows: M[r][c] = component r of column c
    M=[[c0[0],c1[0],c2[0]],[c0[1],c1[1],c2[1]],[c0[2],c1[2],c2[2]]]
    rhs=[Fr(1),Fr(0),Fr(0)]
    # gaussian elimination
    for col in range(3):
        piv=next(r for r in range(col,3) if M[r][col]!=0)
        M[col],M[piv]=M[piv],M[col]; rhs[col],rhs[piv]=rhs[piv],rhs[col]
        pv=M[col][col]
        M[col]=[v/pv for v in M[col]]; rhs[col]/=pv
        for r in range(3):
            if r!=col and M[r][col]!=0:
                f=M[r][col]
                M[r]=[v-f*w for v,w in zip(M[r],M[col])]
                rhs[r]-=f*rhs[col]
    return (rhs[0],rhs[1],rhs[2])

def qpow_rho(k):
    # rho^k as triple, k>=0
    r=(Fr(1),Fr(0),Fr(0))
    for _ in range(k): r=qmul(r,(Fr(0),Fr(1),Fr(0)))
    return r

# ---------- orbit profiles ----------
# COEF[A,B,C] triples from period4_monodromy.py (qc(a,b,c)=a+b rho+c rho^2)
COEF = [
    [(1, 2/9, 1/18), (8/9, 7/36, 1/18), (0, -2/9, -1/18)],
    [(29/27, 4/27, 2/27), (49/36, 2/9, 1/9), (-2/27, -4/27, -2/27)],
    [(23/27, -2/27, 2/27), (17/9, 1/9, 2/9), (4/27, 2/27, -2/27)],
    [(1, 1/2, 0), (5/4, 1/2, 0), (0, -1/2, 0)],
]
def qc(t): return (Fr(t[0]).limit_denominator(10**9),
                   Fr(t[1]).limit_denominator(10**9),
                   Fr(t[2]).limit_denominator(10**9))
# NOTE: floats like 2/9 are exact binary? No -- 2/9 is not exact in float.
# Rebuild triples as exact Fractions from the decimal strings instead.
COEF_S = [
    [('1','2/9','1/18'), ('8/9','7/36','1/18'), ('0','-2/9','-1/18')],
    [('29/27','4/27','2/27'), ('49/36','2/9','1/9'), ('-2/27','-4/27','-2/27')],
    [('23/27','-2/27','2/27'), ('17/9','1/9','2/9'), ('4/27','2/27','-2/27')],
    [('1','1/2','0'), ('5/4','1/2','0'), ('0','-1/2','0')],
]
def qcs(t):
    out=[]
    for s in t:
        v=[]
        for x in s:
            if '/' in x:
                n,d=x.split('/'); v.append(Fr(int(n),int(d)))
            else:
                v.append(Fr(int(x),1) if '.' not in x else Fr(x))
        out.append(tuple(v))
    return out

# Y_i[k] = (A + B k) 2^-k + C rho^k
pow2=[Fr(1)]
for k in range(N+1): pow2.append(pow2[-1]/2)
rhopow=[(Fr(1),Fr(0),Fr(0))]
for k in range(N): rhopow.append(qmul(rhopow[-1],(Fr(0),Fr(1),Fr(0))))

Y=[]
for ph in COEF_S:
    A,B,C=[qcs([t])[0] for t in ph]  # each t is one triple already
    prof=[]
    for k in range(N):
        # (A + B k) 2^-k + C rho^k
        t1=qadd(qscale(A,pow2[k]), qscale(B, Fr(k)*pow2[k]))
        t2=qmul(C, rhopow[k])
        prof.append(qadd(t1,t2))
    Y.append(prof)

STEPS=[2,2,1,1]
# D_i = Dval(Y_i): T2 -> 2Y[0]+Y[1]; T1 -> Y[0]+Y[1]
Dinv=[]
for i,tk in enumerate(STEPS):
    a=Y[i]
    if tk==2: D=qadd(qscale(a[0],Fr(2)),a[1])
    else:     D=qadd(a[0],a[1])
    Dinv.append(qinv(D))

def stencil(d, kind):
    n=len(d); out=[(Fr(0),Fr(0),Fr(0))]*n
    if kind==2:
        out[0]=qadd(qscale(d[0],Fr(2)),d[1])
        for k in range(1,n-1):
            out[k]=qadd(qadd(qscale(d[k],Fr(2)),d[k+1]),d[k-1])
        out[n-1]=qadd(qscale(d[n-1],Fr(2)),d[n-2])
    else:
        for k in range(n-1): out[k]=qadd(d[k],d[k+1])
        out[n-1]=d[n-1]
    return out

def lstep(d, i):
    a,b,tk=Y[i],Y[(i+1)%4],STEPS[i]
    Di=Dinv[i]
    s0,s1=(Fr(2),Fr(1)) if tk==2 else (Fr(1),Fr(1))
    dD=qadd(qscale(d[0],s0),qscale(d[1],s1))
    st=stencil(d,tk)
    out=[(Fr(0),Fr(0),Fr(0))]*N
    for k in range(N):
        corr=qmul(b[k],dD)
        out[k]=qmul(qsub(st[k],corr),Di)
    return out

if __name__=='__main__':
    # seed d[1]=1
    d=[(Fr(0),Fr(0),Fr(0))]*N
    d[1]=(Fr(1),Fr(0),Fr(0))
    t0=time.time()
    with open('bp4_exact_N1600.txt','w') as f:
        for p in range(0,PMAX+1):
            if p>0:
                for i in range(4):
                    d=lstep(d,i)
            c=d[1]
            f.write(f'{p} {c[0].numerator}/{c[0].denominator} '
                    f'{c[1].numerator}/{c[1].denominator} '
                    f'{c[2].numerator}/{c[2].denominator}\n')
            if p%50==0 and p>0: print(f'p={p} t={time.time()-t0:.0f}s',flush=True)
    print('done',PMAX,'terms in',time.time()-t0,'s')
    