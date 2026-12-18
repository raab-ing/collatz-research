# -*- coding: utf-8 -*-
"""proof_deformed_analysis.py — test the correction structure of the deformed ratio Phi_t.
THE decisive experimental test of Step 3: if integer-power corrections survive the
deformation, Theorem S's shape is confirmed for the shadow; if half-powers appear,
the theorem shape must be revised."""
import pickle, sys
from mpmath import mp, mpf, mpc, sqrt, matrix, lu_solve, power
mp.dps=80

def load():
    return pickle.load(open('data/deformed-counts-19-12.pkl','rb'))

def fit(vals, ns, cols):
    """least squares fit of vals = sum c_i col_i(n) in high precision"""
    m=len(cols)
    A=matrix(len(ns),m)
    for i,n in enumerate(ns):
        for j,col in enumerate(cols):
            A[i,j]=col(n)
    b=matrix(len(ns),1)
    for i,v in enumerate(vals): b[i,0]=v
    # normal equations
    AtA=matrix(m,m); Atb=matrix(m,1)
    for i in range(m):
        for j in range(m):
            AtA[i,j]=sum(A[r,i]*A[r,j] for r in range(len(ns)))
        Atb[i,0]=sum(A[r,i]*b[r,0] for r in range(len(ns)))
    c=lu_solve(AtA,Atb)
    resid=[b[r,0]-sum(c[j,0]*A[r,j] for j in range(m)) for r in range(len(ns))]
    rms=sqrt(sum(x*x for x in resid)/len(resid))
    return [c[j,0] for j in range(m)], rms

def main(tmin=30,tmax=None):
    d=load()
    ts=sorted(d.keys())
    if tmax is None: tmax=max(ts)
    use=[t for t in ts if tmin<=t<=tmax]
    ns=[d[t][0] for t in use]
    phi=[d[t][2]/d[t][1] for t in use]   # complex ratio
    # fit real and imaginary parts separately — report complex coefficients
    def fitcomplex(comp):
        vals=[comp(p) for p in phi]
        # model integer: phi_inf + c1/n + c2/n^2 + c3/n^3
        ci,rms_i=fit(vals,ns,[lambda n:mpf(1),lambda n:1/mpf(n),lambda n:1/mpf(n)**2,lambda n:1/mpf(n)**3])
        # model half: phi_inf + d1/sqrt(n) + c1/n + d2/n^1.5
        ch,rms_h=fit(vals,ns,[lambda n:mpf(1),lambda n:1/sqrt(mpf(n)),lambda n:1/mpf(n),lambda n:1/power(mpf(n),mpf('1.5'))])
        return ci,rms_i,ch,rms_h
    for name,comp in [('real',lambda z:z.real),('imag',lambda z:z.imag)]:
        ci,rms_i,ch,rms_h=fitcomplex(comp)
        print(f'{name}: integer-power model rms {float(rms_i):.3e}   half-power model rms {float(rms_h):.3e}')
        print(f'   integer: phi_inf={float(ci[0]):.8f} c1={float(ci[1]):+.6f} c2={float(ci[2]):+.4f} c3={float(ci[3]):+.2f}')
        print(f'   half:    phi_inf={float(ch[0]):.8f} d1(half)={float(ch[1]):+.6e} c1={float(ch[2]):+.4f} d2={float(ch[3]):+.4f}')
    print()
    print('VERDICT: integer corrections confirmed if integer rms << half rms AND fitted leading')
    print('half-power coefficient d1 consistent with zero')
    # also direct ratio convergence — increments
    print()
    print('increment decay check: |Phi_{t+1}-Phi_t| * n^2 should converge if exponent 2:')
    for t in [40,50,60,70,80]:
        if t+1 in d and t in d:
            p0=d[t][2]/d[t][1]; p1=d[t+1][2]/d[t+1][1]
            n=d[t][0]
            inc=abs(p1-p0)
            print(f'  t={t}: |inc|={float(inc):.4e}  |inc|*n^2={float(inc*n*n):.4f}  |inc|*n^1.5={float(inc*n**1.5):.4f}')

if __name__=='__main__':
    main(int(sys.argv[1]) if len(sys.argv)>1 else 30)
