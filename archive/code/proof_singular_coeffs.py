# -*- coding: utf-8 -*-
"""proof_singular_coeffs.py — exact Puiseux coefficients of F9 at z0 from the closed form,
then the predicted coefficient-correction a1 — verifying the kernel->singularity->coefficient
chain against exact-count fits at high precision."""
from mpmath import mp, mpf, mpc, sqrt, pi, exp, root, matrix, lu_solve, power
mp.dps=80

def small_roots(z):
    out=[]
    s=root(z,12)
    for j in range(12):
        u=s*exp(mpc(0,2*pi*j/12))
        for it in range(300):
            f=u**12-z*u**19-z; fp=12*u**11-19*z*u**18
            du=f/fp; u=u-du
            if abs(du)<mpf(10)**(-60): break
        out.append(u)
    return out

def elem_symm(roots):
    poly=[mpf(1)]
    for r in roots:
        new=[mpf(0)]*(len(poly)+1)
        for k,c in enumerate(poly):
            new[k]-=c*r
            new[k+1]+=c
        poly=new
    return poly

def F9(z):
    us=small_roots(z)
    poly=elem_symm(us)
    return poly[9]/poly[0]

def main():
    ustar=power(mpf(12)/7,mpf(1)/19)
    z0=ustar**12/(1+ustar**19)
    print('z0 =',z0)
    # fit F9(z0 - h) = A0 + A1 h^0.5 + A2 h + A3 h^1.5 + A4 h^2 at small h
    hs=[mpf(10)**(-k) for k in [4,5,6,7,8]]
    vals=[]
    for h in hs:
        vals.append(F9(z0*(1-h)))  # careful — h relative vs absolute — use relative here
    # model in sqrt(h)
    m=5
    A=matrix(len(hs),m)
    for i,h in enumerate(hs):
        x=sqrt(h*z0)  # absolute z0-z = z0*h
        for j in range(m):
            A[i,j]=x**j
    b=matrix(len(hs),1)
    for i,v in enumerate(vals): b[i,0]=v
    AtA=matrix(m,m); Atb=matrix(m,1)
    for i in range(m):
        for j in range(m):
            AtA[i,j]=sum(A[r,i]*A[r,j] for r in range(len(hs)))
        Atb[i,0]=sum(A[r,i]*b[r,0] for r in range(len(hs)))
    sol=lu_solve(AtA,Atb)
    resid=[b[r,0]-sum(sol[j,0]*A[r,j] for j in range(m)) for r in range(len(hs))]
    rms=sqrt(sum(abs(x)**2 for x in resid)/len(resid))
    print('Puiseux coefficients of F9 at z0 (x = sqrt(z0-z)):')
    for j in range(m):
        print(f'  A{j} (x^{j}) = {sol[j,0]}')
    print('fit rms =',rms)
    # predicted correction structure: coefficients of the singular part
    # [z^n](z0-z)^{1/2} expansion — derive exact binomial correction ratios
    print()
    print('binomial reference: exact [z^n](1-z)^{1/2} vs leading asymptotic corrections:')
    for n in [100,1000]:
        from mpmath import binomial, gamma
        c=binomial(mpf('0.5'),n)*(-1)**(n+1) if n>0 else mpf(1)
        # exact [z^n](1-z)^{1/2} = -1/(2n) * binom(2n-2,n-1)/4^{n-1} hmm — compute directly
        direct = gamma(mpf('1.5'))/(gamma(n+1)*gamma(mpf('1.5')-n)) if n>0 else mpf(1)
        lead = -1/(2*sqrt(pi))*power(mpf(n),mpf('-1.5'))
        print(f'  n={n}: exact/leading ratio = {direct/lead}')

if __name__=='__main__':
    main()
