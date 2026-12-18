# -*- coding: utf-8 -*-
"""proof_verify_step1.py — machine validation of the kernel solution and closed form.
Verifies: small roots Newton residuals, boundary series = exact counts, closed form = exact counts.
Run: python proof_verify_step1.py  — prints PASS/FAIL lines."""
from mpmath import mp, mpf, mpc, root, exp, pi, matrix, lu_solve, power
mp.dps=80
import pickle, sys

def small_roots(z):
    out=[]
    s=root(z,12)
    for j in range(12):
        u=s*exp(mpc(0,2*pi*j/12))
        for it in range(200):
            f=u**12-z*u**19-z; fp=12*u**11-19*z*u**18
            du=f/fp; u=u-du
            if abs(du)<mpf(10)**(-45): break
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

def main():
    d=pickle.load(open('data/exact-counts-19-12.pkl','rb'))
    ok=True
    for zz in ['0.001','0.01','0.1','0.3']:
        z=mpf(zz)
        us=small_roots(z)
        maxres=max(abs(u**12-z*u**19-z) for u in us)
        poly=elem_symm(us)
        F9=poly[9]/poly[0]
        pred=sum(mpf(c)*power(z,n) for t,(n,c) in sorted(d.items()))
        ratio=F9/pred
        passed=abs(ratio-1)<mpf('1e-40') and maxres<mpf('1e-40')
        ok=ok and passed
        print(f'z={zz}: root-residual {float(maxres):.2e}  F9/exact-1 = {float(abs(ratio-1)):.2e}  {"PASS" if passed else "FAIL"}')
    print('OVERALL:', 'PASS' if ok else 'FAIL')
    return ok

if __name__=='__main__':
    sys.exit(0 if main() else 1)
