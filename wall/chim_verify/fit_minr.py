import re, math
# parse all minr_b*.txt champion transitions
pts=[]
for f in ['minr_b30.txt','minr_b32.txt','minr_b34.txt','minr_b36.txt']:
    try:
        for line in open(f):
            mm=re.match(r'm=(\d+) min=(\d+)',line)
            if mm: pts.append((int(mm.group(1)),int(mm.group(2))))
    except: pass
pts=sorted(set(pts))
print(f"{len(pts)} points, m range {pts[0][0]}-{pts[-1][0]}")
# fit log2(min_r) = a + b*sqrt(m)  and  = a + b*m  (on m>=100 for asymptotic)
import numpy as np
for lo in [50,100,150,200]:
    d=[(m,math.log2(x)) for m,x in pts if m>=lo]
    if len(d)<5: continue
    ms=np.array([p[0] for p in d],float); ys=np.array([p[1] for p in d])
    # sqrt fit
    A=np.vstack([np.ones(len(ms)),np.sqrt(ms)]).T; c1,res1,_,_=np.linalg.lstsq(A,ys,rcond=None)
    r1=1-res1[0]/np.sum((ys-ys.mean())**2) if len(res1) else 0
    # linear fit
    A2=np.vstack([np.ones(len(ms)),ms]).T; c2,res2,_,_=np.linalg.lstsq(A2,ys,rcond=None)
    r2=1-res2[0]/np.sum((ys-ys.mean())**2) if len(res2) else 0
    # also fit log2 = a + b*m^p scan p
    best=None
    for p in [0.3,0.4,0.5,0.6,0.7,0.8,0.9,1.0]:
        A3=np.vstack([np.ones(len(ms)),ms**p]).T; c3,res3,_,_=np.linalg.lstsq(A3,ys,rcond=None)
        ss=np.sum((ys-A3@c3)**2); 
        if best is None or ss<best[0]: best=(ss,p,c3)
    print(f"m>={lo}: n={len(d)} sqrt-fit c={c1[1]:.3f} R2={r1:.4f} | linear c={c2[1]:.5f} R2={r2:.4f} | best p={best[1]} ss={best[0]:.2f}")
