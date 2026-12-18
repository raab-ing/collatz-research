"""mc_tp2.py — verify total positivity of A_1,A_2 for K=5..8 via all minors,
and check STP (strict) of powers/products.  Also test a cleaner sufficient
condition: A_g = P_g * T or LU structure.
"""
import numpy as np
from itertools import combinations
from mc_tp import build_A

def all_minors_sign(M, tol=1e-9):
    n=M.shape[0]; minv=np.inf; nneg=0; nzero=0; ntot=0; minloc=None
    for k in range(1,n+1):
        for rows in combinations(range(n),k):
            for cols in combinations(range(n),k):
                d=np.linalg.det(M[np.ix_(rows,cols)])
                ntot+=1
                if d<-tol: nneg+=1
                if abs(d)<=tol: nzero+=1
                if d<minv: minv=d;minloc=(k,rows,cols)
    return minv,nneg,nzero,ntot,minloc

if __name__=='__main__':
    import sys
    Ks=[int(x) for x in sys.argv[1].split(',')] if len(sys.argv)>1 else [6,7]
    for K in Ks:
        for g in (1,2):
            A=build_A(g,K)
            mv,nneg,nzero,ntot,loc=all_minors_sign(A)
            print(f"K={K} A_{g}: minors={ntot} neg={nneg} zero={nzero} min={mv:.3f} loc={loc}")
