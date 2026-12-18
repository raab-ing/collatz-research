"""detpllt_probe11b.py — sigma marginal shape at m=3629 (probabilities only, log-safe)."""
import math
ALPHA=math.log(3)/math.log(2)
def ceil_div(a,b): return -((-a)//b)
def E_list(k,d,L,m):
    E=[]
    for v in range(1,m+1):
        Dv=ceil_div(k*(v-1),d)
        if v==1: Dv=max(Dv,1)
        E.append(min(Dv,L))
    return E
k,d,s=5755,3631,3
L=k-1-s; m=d-2
E=E_list(k,d,L,m)
# work with normalized distribution (float) - probabilities, not counts
f={0:1.0}
snaps={}
for v in range(1,m):
    gv=E[v]-E[v-1]
    maxs=max(f)
    arr=[0.0]*(maxs+gv+2)
    for sg,c in f.items(): arr[sg]=c
    suff=[0.0]*(len(arr)+1)
    for i in range(len(arr)-1,-1,-1): suff[i]=suff[i+1]+arr[i]
    nf={}
    for sp in range(0,maxs+gv):
        lo=max(0,sp-gv+1); c=suff[lo]
        if c: nf[sp]=c
    f=nf
    # normalize periodically to avoid underflow
    if v%50==0:
        tot=sum(f.values()); f={sg:c/tot for sg,c in f.items()}
    if v in (m//2, m-1): snaps[v]=dict(f)
for v in sorted(snaps):
    dd=snaps[v]; tot=sum(dd.values())
    dd={sg:c/tot for sg,c in dd.items()}
    mean=sum(sg*c for sg,c in dd.items())
    p5=sum(c for sg,c in dd.items() if sg>5)
    p12=sum(c for sg,c in dd.items() if sg>12)
    p30=sum(c for sg,c in dd.items() if sg>30)
    p0=dd.get(0,0); p1=dd.get(1,0); p2=dd.get(2,0); p3=dd.get(3,0)
    print(f"v={v}: mean_sig={mean:.3f} P0={p0:.3f} P1={p1:.3f} P2={p2:.3f} P3={p3:.3f} P>5={p5:.4f} P>12={p12:.2e} P>30={p30:.2e} maxkey={max(dd)}")
