"""Direct certificate check on killed-walk object: ET_L = Z(L,w0)/C(L,w0)
via fk_dp.dp_tilted at record (k,d,s) -> (L=k-1-s, w0=d-2).
Compare |ET_L - L_s| * k^gamma vs empirical K_s and threshold."""
import math, json, sys
sys.path.insert(0,'scratch')
from sig_Phi_expansion import upper_records
from fk_dp import dp_tilted
import numpy as np

Ls={}
tw=json.load(open('scratch/twist_Ls_Ks.json'))
for s,v in tw.items(): Ls[int(s)]=complex(v['Ls_re'],v['Ls_im'])

maxw=int(sys.argv[1]) if len(sys.argv)>1 else 20000
maxl=int(sys.argv[2]) if len(sys.argv)>2 else 30000
recs=upper_records(maxw,maxl)
print("records",len(recs),"k",recs[0][0],"..",recs[-1][0])

# for each s, gather (k, ET_L)
ETs={s:[] for s in range(3,16)}
for (k,d) in recs:
    for s in range(3,16):
        L=k-1-s; w0=d-2
        if L<=50 or w0<=0: continue
        logC,zre,zim,ls=dp_tilted(L,w0)
        if logC<-1e200 or logC!=logC: continue
        ET=complex(zre,zim)
        ETs[s].append((k,ET,L))

for s in range(3,16):
    data=ETs[s]
    if not data: continue
    Ls_s=Ls.get(s)
    # K_s(gamma)=sup |ET-Ls|*k^gamma over records (k is the CF length ~ certificate k)
    for g in [0.4,0.45,0.5,1.0]:
        Ks=max(abs(ET-Ls_s)*k**g for k,ET,L in data)
        print(f's={s} g={g}: K_s={Ks:.3f}  (n={len(data)}, k {data[0][0]}..{data[-1][0]})')
    # show convergence
    print('   last3:',[(k,round(ET.real,4),round(ET.imag,4)) for k,ET,L in data[-3:]])
