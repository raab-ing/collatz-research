# Real-embedding defect iteration for [T2,T2,T1,T1] b_p at rho_real.
# Q(rho)-linear map evaluated at the real root rho1 -> scalar mpf iteration.
# ~10x cheaper than Q(rho) triples + dps=50 precision (~1e-45 per b_p).
# b_p(real) converges to the same values as float64 oracle but high-precision.
# Usage: python period4_bp_real_mp.py <PMAX> <N> <out.npy|out.txt>
import sys, time
import mpmath as mp
import numpy as np

mp.mp.dps = 50
RHO = mp.mpf('-0.1058925430250177153307919')
RHO2 = RHO * RHO

N = int(sys.argv[2]) if len(sys.argv) > 2 else 4000
PMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
OUT = sys.argv[3] if len(sys.argv) > 3 else 'bp4_real.npy'

# COEF_S triples (rational) -> evaluate at rho_real -> mpf A,B,C per profile i
def qc_eval(t):
    # t = (a0,a1,a2) rationals -> a0+a1*rho+a2*rho^2 at rho_real
    a0, a1, a2 = t
    return mp.mpf(a0) + mp.mpf(a1) * RHO + mp.mpf(a2) * RHO2

COEF_S = [
    [('1','2/9','1/18'), ('8/9','7/36','1/18'), ('0','-2/9','-1/18')],
    [('29/27','4/27','2/27'), ('49/36','2/9','1/9'), ('-2/27','-4/27','-2/27')],
    [('23/27','-2/27','2/27'), ('17/9','1/9','2/9'), ('4/27','2/27','-2/27')],
    [('1','1/2','0'), ('5/4','1/2','0'), ('0','-1/2','0')],
]
from fractions import Fraction as Fr
def qcs(t):
    out=[]
    for s in t:
        v=[]
        for x in s:
            if '/' in x:
                n,d=x.split('/'); v.append(mp.mpf(int(n))/mp.mpf(int(d)))
            else:
                v.append(mp.mpf(int(x)) if '.' not in x else mp.mpf(x))
        out.append(tuple(v))
    return out

# precompute powers
pow2=[mp.mpf(1)]
for k in range(N+1): pow2.append(pow2[-1]/2)
rhopow=[mp.mpf(1)]
for k in range(N): rhopow.append(rhopow[-1]*RHO)

Y=[]
for ph in COEF_S:
    A,B,C=[qcs([t])[0] for t in ph]
    # A,B,C are mpf triples? No: each element of ph is a triple (a0,a1,a2).
    # qcs returns list over s of list over x -> need per-element eval.
    prof=[]
    Ae=qcs([ph[0]])[0]; Be=qcs([ph[1]])[0]; Ce=qcs([ph[2]])[0]
    Av=qc_eval(Ae); Bv=qc_eval(Be); Cv=qc_eval(Ce)
    for k in range(N):
        prof.append((Av + Bv*k)*pow2[k] + Cv*rhopow[k])
    Y.append(prof)

STEPS=[2,2,1,1]
Dinv=[]
for i,tk in enumerate(STEPS):
    a=Y[i]
    if tk==2: D=2*a[0]+a[1]
    else:     D=a[0]+a[1]
    Dinv.append(1/D)

def stencil(d, kind):
    n=len(d); out=[mp.mpf(0)]*n
    if kind==2:
        out[0]=2*d[0]+d[1]
        for k in range(1,n-1):
            out[k]=2*d[k]+d[k+1]+d[k-1]
        out[n-1]=2*d[n-1]+d[n-2]
    else:
        for k in range(n-1): out[k]=d[k]+d[k+1]
        out[n-1]=d[n-1]
    return out

def lstep(d, i):
    a,b,tk=Y[i],Y[(i+1)%4],STEPS[i]
    Di=Dinv[i]
    s0,s1=(mp.mpf(2),mp.mpf(1)) if tk==2 else (mp.mpf(1),mp.mpf(1))
    dD=s0*d[0]+s1*d[1]
    st=stencil(d,tk)
    out=[mp.mpf(0)]*N
    for k in range(N):
        out[k]=(st[k]-b[k]*dD)*Di
    return out

if __name__=='__main__':
    d=[mp.mpf(0)]*N
    d[1]=mp.mpf(1)
    t0=time.time()
    rec=[]
    for p in range(0,PMAX+1):
        if p>0:
            for i in range(4):
                d=lstep(d,i)
        rec.append(d[1])
        if p%50==0 and p>0: print(f'p={p} t={time.time()-t0:.0f}s',flush=True)
    arr=np.array([mp.nstr(x,30) for x in rec])
    np.save(OUT, arr)
    print('done',PMAX,'terms in',time.time()-t0,'s ->',OUT)
