"""detpllt_probe5.py — analyze O(1/L) coefficient c_s from det_record_rows.json.
M_over_NORM = K_s + c_s/L (+ higher). Extract per-(k,s) then per-s fit over large k.
Also: is c_s smooth/structured in s? Compare across k (record-independence check).
"""
import json, math
import numpy as np

d=json.load(open('det_record_rows.json'))
RHO=math.log(2)/math.log(3); ALPHA=1/RHO
# group by s
bys={}
for r in d: bys.setdefault(r['s'],[]).append(r)

print("s | x_s*=rho(s+1)-2 | per-record K_eff=M/N at largest k | c_s estimate")
# For each s, take two largest k, compute implied c from M/N = K + c/L assuming common K~1.0028
# Better: fit M/N = K_s + c_s/L over all k for fixed s (least squares)
for s in sorted(bys):
    rows=sorted(bys[s],key=lambda r:r['k'])
    Ls=np.array([r['L'] for r in rows],float)
    Mn=np.array([r['M_over_NORM'] for r in rows])
    # fit Mn = K + c/L using only k>=22619 (deep records) 
    deep=[(r['L'],r['M_over_NORM']) for r in rows if r['k']>=22619]
    if len(deep)>=3:
        x=np.array([1.0/l for l,_ in deep]); y=np.array([m for _,m in deep])
        A=np.vstack([np.ones_like(x),x]).T
        coef,res,_,_=np.linalg.lstsq(A,y,rcond=None)
        K,c=coef
        pred=A@coef; rms=np.sqrt(np.mean((y-pred)**2))
        xs=RHO*(s+1)-2
        print(f"s={s:2d} x*={xs:7.4f} K={K:.6f} c={c:9.4f} rms={rms:.2e} n={len(deep)}")
    else:
        # just report last value
        r=rows[-1]
        print(f"s={s:2d} x*={RHO*(s+1)-2:7.4f} (few pts) last M/N={r['M_over_NORM']:.6f} k={r['k']}")
