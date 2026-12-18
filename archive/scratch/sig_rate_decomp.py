"""sig_rate_decomp.py — decompose |Phi-L_s|*k into endpoint-drift vs bulk
finite-size contributions, using the ext2 scan.

Phi_{k,s} = F(x_L, m);  x_L = x_s^* - rho*delta, delta = k - d*alpha.
Model: Phi - L_s = A_s * delta + B_s / m  (+ smaller), where A_s ~ -L_s'(x_s*)*rho
(endpoint drift, delta-dependent) and B_s/m is the smooth bulk finite-size term.
Since m ~ rho*k ~ rho*d, 1/m ~ 1/(rho k).
We test: is |Phi-L_s|*k flat? does it correlate with delta*k?
"""
import csv, math, cmath
import numpy as np

ALPHA = math.log2(3.0)
rho = 1.0/ALPHA

rows = list(csv.DictReader(open('data/cst-memory-family-scan-ext2.csv')))
data = {}
for r in rows:
    try:
        k=int(r['length']); s=int(r['gap_sum']); L=int(r['prefix_length']); w0=int(r['prefix_weight'])
        phi=complex(float(r['char_real']),float(r['char_imag']))
    except Exception: continue
    if math.isnan(phi.real): continue
    data[(k,s)]=(L,w0,phi)

ks=sorted({k for (k,s) in data})
print('n records',len(ks),'k:',ks[:5],'...',ks[-5:])

# per-s: L_s from largest 3 records (as twist memo); then residuals
for s in [3,5,8,11,15]:
    pts=[]
    for k in ks:
        if (k,s) in data:
            L,w0,phi=data[(k,s)]; d=w0+2
            delta=k-d*ALPHA
            pts.append((k,L,d,delta,phi))
    # L_s: fit on 3 largest k
    fit=[p for p in pts[-3:]]
    xs=[1.0/p[1] for p in fit]; ys=[p[4] for p in fit]
    n=len(xs); sx=sum(xs); sxx=sum(x*x for x in xs); sy=sum(ys); sxy=sum(x*y for x,y in zip(xs,ys))
    det=n*sxx-sx*sx
    b=(n*sxy-sx*sy)/det; a=(sy-b*sx)/n   # phi ~ a + b/L ; a=Ls, b=Ks
    Ls=a
    print(f"\n=== s={s}: Ls={a:.6f}  Ks={b:.3f} ===")
    # residuals |phi-Ls|*k and correlation with delta*k
    dk=[]; rk=[]; phik=[]
    for (k,L,d,delta,phi) in pts:
        res=phi-Ls
        dk.append(delta*k); rk.append(abs(res)*k); phik.append(res*k)
    dk=np.array(dk); rk=np.array(rk)
    # correlation on deep half
    half=len(dk)//2
    c=np.corrcoef(dk[half:],rk[half:])[0,1]
    print(f"  deep records ({len(dk)-half}): corr(delta*k, |res|*k)={c:.3f}")
    print(f"  |res|*k: min={rk.min():.2f} max={rk.max():.2f} (deep: {rk[half:].min():.2f}..{rk[half:].max():.2f})")
    print(f"  delta*k range deep: {dk[half:].min():.3f}..{dk[half:].max():.3f}")
    # show last 8 records detail
    for (k,L,d,delta,phi) in pts[-8:]:
        res=phi-Ls
        print(f"    k={k:6d} L={L:6d} d={d:6d} delta*k={delta*k:8.3f} |res|*k={abs(res)*k:8.2f} res*k={res*k:.3f}")
