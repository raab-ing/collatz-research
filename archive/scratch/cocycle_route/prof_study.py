"""Accrual profile prof[p] across records at fixed positions.
Check convergence, exact values at forced positions, drift structure."""
from fractions import Fraction
from exact_dp import minw_list, forward, backward, profile

def get_prof(L,w0):
    mw=minw_list(L)
    F,G=forward(L,w0,mw)
    C=F[L][w0]
    B=backward(L,w0,mw)
    Pnum,den,_=profile(L,w0,mw,F,B)
    return [Fraction(Pnum[p],den) for p in range(1,L+1)], C

# s=3 records
recs=[(145,92),(229,145),(313,198),(397,251),(481,304)]
profs=[]
for L,w0 in recs:
    pr,C=get_prof(L,w0)
    profs.append(pr)
    print(f'L={L} w0={w0} C={C}')

print('\nprof[p] at fixed positions (float, then exact for small p):')
for p in list(range(1,16))+[20,30,50,100]:
    vals=[float(pr[p-1]) for pr in profs]
    print(f'p={p:3d}: '+' '.join(f'{v:.6f}' for v in vals))

print('\nexact prof[3..8] for largest L:')
for p in range(3,9):
    print(f'p={p}: {profs[-1][p-1]} = {float(profs[-1][p-1]):.8f}')
