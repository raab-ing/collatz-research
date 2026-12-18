# -*- coding: utf-8 -*-
"""pp_companion_test.py — direct numerical verification of the parametric-PP architecture.
The height recurrence for the resolvent solution g(H;z):
  g(H) = z a(H-7) g(H-7) + z g(H+12)   (+boundary source)
Write forward-in-H as companion matrix product. State vector dimension 19:
  V(H) = (g(H), g(H-1), ..., g(H-18))^T hmm — need correct form.
The recurrence z g(H+12) = g(H) - z a(H-7) g(H-7) gives g(H+12) in terms of
earlier values: a recurrence of order 19 in H (indices H+12 down to H-7).
Companion matrix M_H(z): state at level H+1 from state at level H.
TEST 1: undeformed — constant matrix M(z): eigenvalues should satisfy kernel in
appropriate variable. TEST 2: product convergence/rank-one structure."""
from mpmath import mp, mpf, mpc
import numpy as np

def companion(zfun, H, z):
    """one-step matrix taking window W(H)=(g(H+11),g(H+10),...,g(H-7))^T to W(H+1).
    g(H+12) = (g(H) - z a(H-7) g(H-7))/z   [from z g(H+12) = g(H) - z a(H-7) g(H-7)]
    careful: source-free homogeneous version."""
    M=np.zeros((19,19),dtype=complex)
    a=zfun(H-7)
    # row 0: g(H+12) expressed in window entries
    # window indices: position k holds g(H+11-k).  g(H) is at k=11, g(H-7) at k=18
    M[0,11]=1.0/z
    M[0,18]=-a   # -z a /z = -a hmm wait: (g(H) - z a g(H-7))/z = g(H)/z - a g(H-7)
    # rows 1..18: shift down
    for r in range(1,19):
        M[r,r-1]=1.0
    return M

def eigcheck(z):
    # undeformed a=1 constant matrix eigenvalues vs kernel roots
    M=companion(lambda h:1.0, 100, z)
    ev=np.linalg.eigvals(M)
    # predict: eigenvalues u satisfy kernel-transformed equation
    # substituting g(H)=u^H hmm — check: z u^{H+12} = u^H - z u^{H-7}
    #   -> z u^19 = u^7 - z    -> z u^19 - u^7 + z = 0  hmm — compare kernel u^12 - z u^19 - z=0
    #   substitute w=1/u?: z w^-19 - w^-7 + z =0 -> z = w^12 - z w^19 hmm yes:
    #   multiply by w^19: z - w^12 + z w^19 = 0 -> w^12 - z w^19 - z = 0 KERNEL in w=1/u
    return ev

if __name__=='__main__':
    z=0.3
    ev=eigcheck(z)
    # compare with kernel roots w: eigenvalues should be 1/w
    import sys; sys.path.insert(0,'.')
    mp.dps=50
    from kernel_roots import all_roots
    wrs=all_roots(mpf(z))
    inv=sorted([1/float(w.real) for w in wrs if abs(w.imag)<1e-30])
    print('eigenvalue magnitudes sorted:',sorted(np.abs(ev))[:5],'...',sorted(np.abs(ev))[-5:])
    print('1/|kernel root| magnitudes:  ',sorted(float(1/abs(w)) for w in wrs)[:5],'...',sorted(float(1/abs(w)) for w in wrs)[-5:])
    print('MATCH CHECK: eigenvalue moduli should equal 1/|w| for kernel roots w')
    a=sorted(np.abs(ev)); b=sorted(float(1/abs(w)) for w in wrs)
    if len(a)==len(b):
        err=max(abs(x-y) for x,y in zip(a,b))
        print(f'max modulus discrepancy: {err:.3e}')
