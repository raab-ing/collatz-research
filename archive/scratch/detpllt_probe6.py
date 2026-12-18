"""detpllt_probe6.py — frac(L*rho) convergence at records: rate and record-dependence.
a_s = frac(1-(1+s)rho). Compute e_k = L*(frac(L rho)-a_s) wrapped; check if e_k
is constant per s (then c_s record-independent) or varies.
"""
import json, math
import numpy as np
RHO=math.log(2)/math.log(3)
d=json.load(open('det_record_rows.json'))
bys={}
for r in d: bys.setdefault(r['s'],[]).append(r)

def frac(x): return x-math.floor(x)
print("s | a_s | per-record: k, L, frac(L rho), L*(frac-a_s) [wrapped to (-.5,.5])")
for s in sorted(bys):
    a_s=frac(1-(1+s)*RHO)
    print(f"--- s={s} a_s={a_s:.6f}")
    for r in sorted(bys[s],key=lambda r:r['k']):
        L=r['L']; fr=frac(L*RHO)
        diff=fr-a_s
        # wrap to nearest
        while diff>0.5: diff-=1
        while diff<-0.5: diff+=1
        print(f"   k={r['k']:7d} L={L:7d} frac={fr:.6f} L*diff={L*diff:+.4f}  diff={diff:+.2e}")
