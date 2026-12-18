import sys, time
from fractions import Fraction as Fr
sys.argv=['x','205','500']
# replicate period4_bp_exact build at N=500
import period4_bp_exact as E
# E.N=120 fixed; rebuild profiles at N=500 using E's functions
N=500
pow2=[Fr(1)]
for k in range(N+1): pow2.append(pow2[-1]/2)
rhopow=[(Fr(1),Fr(0),Fr(0))]
for k in range(N): rhopow.append(E.qmul(rhopow[-1],(Fr(0),Fr(1),Fr(0))))
Y=[]
for ph in E.COEF_S:
    A,B,C=[E.qcs([t])[0] for t in ph]
    prof=[]
    for k in range(N):
        t1=E.qadd(E.qscale(A,pow2[k]), E.qscale(B, Fr(k)*pow2[k]))
        t2=E.qmul(C, rhopow[k])
        prof.append(E.qadd(t1,t2))
    Y.append(prof)
STEPS=[2,2,1,1]
Dinv=[]
for i,tk in enumerate(STEPS):
    a=Y[i]
    if tk==2: D=E.qadd(E.qscale(a[0],Fr(2)),a[1])
    else: D=E.qadd(a[0],a[1])
    Dinv.append(E.qinv(D))
d=[(Fr(0),Fr(0),Fr(0))]*N; d[1]=(Fr(1),Fr(0),Fr(0))
PRIMES=[1000039,1000000009]
t0=time.time()
for p in range(1,206):
    for i in range(4):
        a,b,tk=Y[i],Y[(i+1)%4],STEPS[i]; Di=Dinv[i]
        s0,s1=(Fr(2),Fr(1)) if tk==2 else (Fr(1),Fr(1))
        dD=E.qadd(E.qscale(d[0],s0),E.qscale(d[1],s1))
        st=E.stencil(d,tk) if hasattr(E,'stencil') else None
        # inline stencil (E.stencil uses len(d)=N ok)
        st=E.stencil(d,tk)
        out=[(Fr(0),Fr(0),Fr(0))]*N
        for k in range(N):
            corr=E.qmul(b[k],dD)
            out[k]=E.qmul(E.qsub(st[k],corr),Di)
        d=out
    if p in (199,200,201):
        # check denominators of all d[k] for the primes
        hits=[]
        for k in range(N):
            c0,c1,c2=d[k]
            for comp in (c0,c1,c2):
                dn=comp.denominator
                for q in PRIMES:
                    if dn%q==0: hits.append((k,q,str(dn)[:20]))
        print(f'p={p}: denom hits={hits[:10]} total={len(hits)} t={time.time()-t0:.0f}s',flush=True)
    if p%50==0: print(f'p={p} t={time.time()-t0:.0f}s',flush=True)
