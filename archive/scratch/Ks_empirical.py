"""Compute empirical K_s(gamma) = sup_records |Phi_{k,s}-L_s| * k^gamma
for the single-point certificate.  Reuses logC_logD/phi_of from
sig_Phi_expansion.py.  L_s taken from twist_Ls_Ks.json (best current fit).
"""
import math, json, sys
import numpy as np
sys.path.insert(0,'scratch')
from sig_Phi_expansion import upper_records, phi_of

# L_s reference (complex) from twist_Ls_Ks.json
Ls={}
tw=json.load(open('scratch/twist_Ls_Ks.json'))
for s,v in tw.items():
    Ls[int(s)]=complex(v['Ls_re'],v['Ls_im'])

gammas=[0.08,0.10,0.11,0.125,1/6,0.15,0.20,1/3,0.5,1.0]
# records up to a computable cap; K_s(gamma) sup is at small/moderate k for gamma<1
maxw=int(sys.argv[1]) if len(sys.argv)>1 else 12000
maxl=int(sys.argv[2]) if len(sys.argv)>2 else 16000
recs=upper_records(maxw,maxl)
print("records",len(recs),"k",recs[0][0],"..",recs[-1][0])

# gather Phi per s
phis={s:[] for s in range(3,16)}
for (k,d) in recs:
    for s in range(3,16):
        if k-1-s<=0: continue
        r=phi_of(k,d,s)
        if r is None: continue
        phi,L=r
        phis[s].append((k,phi))

# K_s(gamma)
print("\n s    "+"  ".join(f"g={g:.3f}" for g in gammas))
Cneed={g:0.0 for g in gammas}
w=json.load(open('scratch/rate_bounds_empirical.json'))  # not weights; recompute below
# weights via assemble_final.weights
sys.path.insert(0,'scratch')
from assemble_final import weights
W=weights()
M=0.032; KLAST=301994; SLACK=0.049
for s in range(3,16):
    row=[]
    Ls_s=Ls.get(s)
    for g in gammas:
        if not phis[s] or Ls_s is None:
            row.append(float('nan')); continue
        Ks=max(abs(phi-Ls_s)*k**g for k,phi in phis[s])
        row.append(Ks)
        Cneed[g]+=abs(W[s])*Ks
    print(f"{s:3d}  "+"  ".join(f"{v:.4g}" for v in row))

print("\n=== single-point certificate: C=sum|w_s|K_s, tail=C*k_last^-g vs slack ===")
print("gamma    C          tail        margin")
for g in gammas:
    tail=Cneed[g]*KLAST**(-g)
    print(f"{g:.3f}   {Cneed[g]:.4f}   {tail:.3e}   {SLACK/tail:.1f}x")
