# -*- coding: utf-8 -*-
"""proof_resolvent_test.py — validate the operator/resolvent formulation of the
pinned ensemble against exact counts. The deformed pinned series must equal the
resolvent matrix element of the height-transfer operator:
  Z(z) = sum_n z^n <e9, T^n e_init>
where e_init is the initial distribution after the forced first step (height 7
at length 1). Test: extract coefficients of the resolvent series numerically
at small z and compare with exact integer/deformed counts."""
import numpy as np, pickle, sys

def build(Hmax, deformed):
    T=np.zeros((Hmax+1,Hmax+1),dtype=complex)
    for h in range(1,Hmax+1):
        if h-12>=1: T[h-12,h]=1.0
        if h+7<=Hmax:
            T[h+7,h]=np.exp(-2j*np.pi*2.0**(-h/12.0)/27.0) if deformed else 1.0
    return T

def resolvent_series(Hmax,deformed,tmax,z):
    """compute sum_t (zT)^n matrix element by direct recurrence:
    v(z) = sum_n (zT)^n v0 — the coefficient structure in z.
    Instead compute exact generating series coefficient-by-coefficient:
    track polynomial in z of degree nmax for the state vector."""
    T=build(Hmax,deformed)
    nmax=4+19*tmax
    # state as dict-of-coeffs too heavy; direct numeric at fixed z:
    # v(z) satisfies v = v0*z_contrib + zT v — geometric series sum:
    # sum_{n} (zT)^n v0 = (1-zT)^-1 v0 — compute resolvent directly
    v0=np.zeros(Hmax+1,dtype=complex)
    # initial walk: forced first up-step to height 7 at length 1 — weight z^1
    # with twist a(source height 0)? the first step source height is 0 —
    # twist a(0) = exp(-2pi i * 1/27) — careful: heights start at 1 inside;
    # the first step is special (outside positive region). For undeformed it's weight 1.
    v0[7]=1.0
    M=np.eye(Hmax+1)-z*T
    sol=np.linalg.solve(M,v0)
    return z*sol  # include the initial z^1 factor

def main():
    d=pickle.load(open('data/deformed-counts-19-12.pkl','rb'))
    # compare: coefficient of z^n in resolvent element vs exact counts.
    # numeric check: evaluate series prediction at small z and compare partial sums
    z=0.01
    tmax=20
    # exact partial series at z, terminal height 9
    exact_und=sum(int(d[t][1])*z**(d[t][0]) for t in range(0,tmax+1))
    exact_def=sum(d[t][2]*z**(d[t][0]) for t in range(0,tmax+1))
    print(f'exact undeformed partial series at z={z}: {exact_und:.12e}')
    print(f'exact deformed partial series at z={z}:   {exact_def:.12e}')
    # resolvent prediction — need to multiply by z^1 (first step) — compare magnitudes
    for Hmax in [120]:
        ru=resolvent_series(Hmax,False,tmax,z)[9]
        rd=resolvent_series(Hmax,True,tmax,z)[9]
        print(f'resolvent Hmax={Hmax} undeformed e9 element: {ru:.12e}')
        print(f'resolvent Hmax={Hmax} deformed e9 element:   {rd:.12e}')
        print(f'ratio resolvent/exact undeformed: {ru/exact_und:.8f}')
        print(f'ratio resolvent/exact deformed:   {rd/complex(exact_def) if exact_def else 0}')

if __name__=='__main__':
    main()
