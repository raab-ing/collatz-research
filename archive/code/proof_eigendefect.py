# -*- coding: utf-8 -*-
"""proof_eigendefect.py — dominant eigenvalues of the height-transfer operators,
undeformed vs deformed. THE direct numerical probe of Lemma D2 (eigenvalue exclusion)
and the coboundary defect: how far the unimodular twist displaces the Perron eigenvalue.

Transfer operator on heights 1..Hmax (index h=1..Hmax):
  up-step from h to h+7 with twist a(h) at the SOURCE height
  down-step from h to h-12 weight 1
  T[new,old]: T[h+7,h] = a(h) (if h+7<=Hmax), T[h-12,h] = 1 (if h-12>=1)
The pinned-count generating function resolvent singularity sits at z0 = 1/lambda1
where lambda1 is the Perron eigenvalue. Undeformed check: lambda1 -> mu = 2^H2(12/19).
"""
import numpy as np
from numpy.linalg import eigvals

def build(Hmax, deformed):
    T=np.zeros((Hmax+1,Hmax+1),dtype=complex)
    for h in range(1,Hmax+1):
        if h-12>=1: T[h-12,h]=1.0
        if h+7<=Hmax:
            if deformed:
                T[h+7,h]=np.exp(-2j*np.pi*2.0**(-h/12.0)/27.0)
            else:
                T[h+7,h]=1.0
    return T

def eig_report(Hmax):
    mu=2.0**(-(12/19)*np.log2(12/19)-(7/19)*np.log2(7/19))
    print(f'Hmax={Hmax}:  (reference mu = 2^H2(12/19) = {mu:.10f})')
    res={}
    for deformed,label in [(False,'undeformed'),(True,'deformed')]:
        T=build(Hmax,deformed)
        ev=eigvals(T)
        order=np.argsort(-np.abs(ev))
        top=ev[order[:5]]
        res[label]=(ev,top)
        print(f'  {label}: top eigenvalues by modulus:')
        for e in top:
            print(f'    |l|={abs(e):.10f}  l={e.real:.10f}{e.imag:+.10f}j')
    ev1,top1=res['undeformed']
    evw,topw=res['deformed']
    l1=ev1[np.argmax(np.abs(ev1))]
    lw=evw[np.argmax(np.abs(evw))]
    print(f'  DEFECT: |lambda1|-|lambda_w| = {abs(l1)-abs(lw):.6e}   ratio |lw|/|l1| = {abs(lw)/abs(l1):.8f}')
    print(f'  undeformed lambda1/mu ratio: {abs(l1)/mu:.8f}  (truncation error indicator)')
    print()
    return res

if __name__=='__main__':
    for Hmax in [60,120,240]:
        eig_report(Hmax)
