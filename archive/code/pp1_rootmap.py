# -*- coding: utf-8 -*-
"""pp1_rootmap.py — PP1 verification: maxmod structure of kernel roots near z0.
For the recurrence-transfer proof architecture, need: for z near z0 (punctured),
the root-modulus ordering — where are ties besides the designed coalescence?"""
from mpmath import mp, mpf, mpc, exp, pi, polyroots
mp.dps=60
import sys

def all_roots(z):
    # kernel: u^12 - z u^19 - z = 0  ->  -z u^19 + u^12 - z = 0
    # coefficients ascending powers: [-z, 0*12, 1 at u^12, 0s, -z at u^19]
    coeff=[mpf(0)]*20
    coeff[0]=-z; coeff[12]=1; coeff[19]=-z
    return polyroots(coeff,maxsteps=200,error=False)

def report(z,tag):
    rs=all_roots(z)
    ms=sorted([(abs(r),r) for r in rs],key=lambda t:-t[0])
    print(f'{tag}: z={mp.nstr(z,8)}')
    print('  moduli ranking (top 8):')
    for i,(m,r) in enumerate(ms[:8]):
        print(f'    {i}: |u|={mp.nstr(m,12)}  arg/pi={mp.nstr(mp.arg(r)/pi,6) if abs(r)>0 else 0}')
    # ties among top moduli
    print('  modulus gaps top4:', [mp.nstr(ms[i][0]-ms[i+1][0],4) for i in range(3)])
    return ms

mp.pretty=False
# z0 exact
ustar=(mpf(12)/7)**(mpf(1)/19)
z0=12/(19*ustar**7)
print(f'z0={mp.nstr(z0,25)}')
print()
# sample points: real below z0, real above, and around circle of radius z0*0.98
for fac,tag in [(0.97,'below'),(0.999,'just below'),(1.0,'AT z0')]:
    report(z0*fac,tag)
    print()
print('around circle |z|=0.999 z0, several arguments:')
for th in [0.0,0.3,1.0,2.0,3.0]:
    z=z0*mpf(0.999)*exp(mpc(0,th))
    rs=all_roots(z)
    ms=sorted([abs(r) for r in rs],reverse=True)
    gaps=[mp.nstr(ms[i]-ms[i+1],4) for i in range(3)]
    print(f'  arg={th}: top moduli {[mp.nstr(m,8) for m in ms[:4]]} gaps {gaps}')
