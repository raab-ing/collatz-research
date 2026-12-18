"""Compute E_pinned[Y^middle] for middle third [L/3,2L/3] and edge pieces,
plus the h-transform comparison, for record-like endpoints.
c[t] = E_bridge[3^{-V_t} 1{up at t}] from b_profile.contrib_profile.
"""
import numpy as np, math, sys, json
sys.path.insert(0,'scratch')
from b_profile import contrib_profile

# record endpoints: (n=L, w0) for s=3-like minimal clearance and a couple s
# w0 = floor(L*rho)+1+m style; use actual record (k,d): L=k-1-s, w0=d-2
# From det_killed_dp test cases: (k,d,s) = (233,147,3),(5755,3631,3),(8917,5626,5)
# Let's use those plus larger via windowed DP? contrib_profile needs full w0.
cases = [(988,624),(1976,1247),(3000,1893),(3952,2494),(5000,3155)]
out={}
for n,wn in cases:
    c = contrib_profile(n,wn)
    L3=n//3; L2=2*n//3
    mid3 = float(c[L3:L2].sum())
    left3 = float(c[:L3].sum()); right3=float(c[L2:].sum())
    # also [T,n-T] for T=L/3 same as mid3; edge windows [0,T],[n-T,n]
    row={'n':n,'w0':wn,'meanB':float(c.sum()),
         'mid3':mid3,'mid3*sqrtL':mid3*math.sqrt(n),
         'left3':left3,'right3':right3,
         'mid3_over_mean':mid3/float(c.sum())}
    out[str(n)]=row
    print(json.dumps(row),flush=True)
json.dump(out,open('scratch/middle_tail_out.json','w'),indent=1)
