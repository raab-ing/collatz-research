"""detpllt_probe10.py — sigma marginal shape: count fraction above thresholds,
and compare g=2 (Catalan) sigma distribution for reference."""
import math
ALPHA=math.log(3)/math.log(2); RHO=1/ALPHA
def ceil_div(a,b): return -((-a)//b)
def E_list(k,d,L,m):
    E=[]
    for v in range(1,m+1):
        Dv=ceil_div(k*(v-1),d)
        if v==1: Dv=max(Dv,1)
        E.append(min(Dv,L))
    return E

def sigma_dp_final(E, checkpoints):
    m=len(E); f={0:1}; snaps={}
    for v in range(1,m):
        gv=E[v]-E[v-1]
        maxs=max(f); arr=[0]*(maxs+gv+2)
        for s,c in f.items(): arr[s]=c
        suff=[0]*(len(arr)+1)
        for i in range(len(arr)-1,-1,-1): suff[i]=suff[i+1]+arr[i]
        nf={}
        for sp in range(0,maxs+gv):
            lo=max(0,sp-gv+1); c=suff[lo]
            if c: nf[sp]=c
        f=nf
        if v in checkpoints: snaps[v]=dict(f)
    return f,snaps

k,d,s=401,253,7
L=k-1-s; m=d-2
E=E_list(k,d,L,m)
# checkpoints at fractions of m
cps={m//4,m//2,3*m//4,m-1}
f,snaps=sigma_dp_final(E,cps)
for v in sorted(snaps):
    dd=snaps[v]; tot=sum(dd.values())
    cum=0; qs={}
    for thr in [1,2,3,5,8,12,20,40,80]:
        c=sum(val for sg,val in dd.items() if sg>thr)
        qs[thr]=c/tot
    # count-weighted mean sigma
    mean=sum(sg*c for sg,c in dd.items())/tot
    # median-ish: smallest sigma with 50% count below
    acc=0; med=0
    for sg in sorted(dd):
        acc+=dd[sg]
        if acc>=tot/2: med=sg;break
    print(f"v={v} ({v/m:.2f}m): tot={tot:.3e} mean_sig={mean:.2f} median={med} "
          f"P(sig>5)={qs[5]:.4f} P(sig>12)={qs[12]:.4f} P(sig>40)={qs[40]:.2e} P(sig>80)={qs[80]:.2e}")

# g=2 constant comparison: Catalan chain sigma distribution at n=251
g2=[2]*(m-1)
# build E so that g=2: E_v = v+const -> E[v]=E[v-1]+2 -> E_v = 2v-1? sigma cap fine
E2=[max(1,2*v-1) for v in range(1,m+1)]  # E_v-E_{v-1}=2
# but need E_m<=... just run chain with gv=2 always
f2={0:1}
for v in range(1,m):
    gv=2; maxs=max(f2); arr=[0]*(maxs+gv+2)
    for s,c in f2.items(): arr[s]=c
    suff=[0]*(len(arr)+1)
    for i in range(len(arr)-1,-1,-1): suff[i]=suff[i+1]+arr[i]
    nf={}
    for sp in range(0,maxs+gv):
        lo=max(0,sp-gv+1); c=suff[lo]
        if c: nf[sp]=c
    f2=nf
tot2=sum(f2.values())
mean2=sum(sg*c for sg,c in f2.items())/tot2
p5=sum(c for sg,c in f2.items() if sg>5)/tot2
p40=sum(c for sg,c in f2.items() if sg>40)/tot2
print(f"\ng=2 Catalan m={m}: tot={tot2:.3e} mean_sig={mean2:.2f} P(>5)={p5:.4f} P(>40)={p40:.4f}")
# Catalan check
from math import comb
print("Catalan_m =", comb(2*m,m)//(m+1), " DP tot =", tot2)
