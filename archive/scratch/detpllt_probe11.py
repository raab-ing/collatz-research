"""detpllt_probe11.py — (a) truncated-state rate lambda_H vs H for the sigma chain;
(b) sigma marginal at larger m (record 5755,3631 s=3, m=3629) - is it still ~O(1)?
For (a): build finite transfer matrix on {0..H} for the ACTUAL g-word of a record,
iterate m steps via matrix power on vector, extract rate C_H(m)^{1/m} vs H.
"""
import math, numpy as np
ALPHA=math.log(3)/math.log(2); RHO=1/ALPHA
def ceil_div(a,b): return -((-a)//b)
def E_list(k,d,L,m):
    E=[]
    for v in range(1,m+1):
        Dv=ceil_div(k*(v-1),d)
        if v==1: Dv=max(Dv,1)
        E.append(min(Dv,L))
    return E

# (b) sigma marginal for big record - sample the DP but only track distribution stats
k,d,s=5755,3631,3
L=k-1-s; m=d-2
E=E_list(k,d,L,m)
f={0:1}
snaps={}
for v in range(1,m):
    gv=E[v]-E[v-1]
    maxs=max(f)
    # cap sigma tracking at 60 for speed (count above negligible? verify)
    if maxs>200: maxs=200
    arr=[0]*(maxs+gv+2)
    for sg,c in f.items():
        if sg<=maxs: arr[sg]=c
    suff=[0]*(len(arr)+1)
    for i in range(len(arr)-1,-1,-1): suff[i]=suff[i+1]+arr[i]
    nf={}
    for sp in range(0,maxs+gv):
        lo=max(0,sp-gv+1); c=suff[lo]
        if c: nf[sp]=c
    f=nf
    if v in (m//2, m-1): snaps[v]=dict(f)
for v in sorted(snaps):
    dd=snaps[v]; tot=sum(dd.values())
    mean=sum(sg*c for sg,c in dd.items())/tot
    p5=sum(c for sg,c in dd.items() if sg>5)/tot
    p12=sum(c for sg,c in dd.items() if sg>12)/tot
    p30=sum(c for sg,c in dd.items() if sg>30)/tot
    print(f"m={m} v={v}: tot~{tot:.3e} mean_sig={mean:.2f} P>5={p5:.4f} P>12={p12:.2e} P>30={p30:.2e} maxkey={max(dd)}")
