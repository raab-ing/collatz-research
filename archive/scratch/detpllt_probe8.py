"""detpllt_probe8.py — sensitivity of C to a single +-1 deadline defect.
If defects are amplitude-harmless (bounded ratio), the frozen-env reduction is safe.
Use sigma DP on moderate record (k=5755,d=3631 -> m=3629 too big for dict DP? sigma_max~sqrt(m log m)~300; m=3629 -> ~1M ops ok in python? maybe slow. Use k=2971? not a record. Use (401,253) m=251 and (5755,3631) with truncated sigma.
"""
import math, json, random
RHO=math.log(2)/math.log(3); ALPHA=math.log(3)/math.log(2)

def ceil_div(a,b): return -((-a)//b)
def E_list(k,d,L,m):
    E=[]
    for v in range(1,m+1):
        Dv=ceil_div(k*(v-1),d)
        if v==1: Dv=max(Dv,1)
        E.append(min(Dv,L))
    return E

def sigma_count(E, Hcap=100000):
    m=len(E); f={0:1}
    for v in range(1,m):
        gv=E[v]-E[v-1]
        if gv<0: return -1
        maxs=max(f) if f else -1
        if maxs>Hcap: maxs=Hcap  # truncate (approx)
        arr=[0]*(maxs+gv+2)
        for s,c in f.items():
            if s<=maxs: arr[s]=c
        suff=[0]*(len(arr)+1)
        for i in range(len(arr)-1,-1,-1): suff[i]=suff[i+1]+arr[i]
        nf={}
        for sp in range(0,maxs+gv):
            lo=max(0,sp-gv+1); c=suff[lo]
            if c: nf[sp]=c
        f=nf
        if not f: return 0
    return sum(f.values())

random.seed(1)
for k,d in [(401,253),(5755,3631)]:
    for s in [3,7]:
        L=k-1-s; m=d-2
        E0=E_list(k,d,L,m)
        C0=sigma_count(E0)
        print(f"(k,d,s)=({k},{d},{s}) m={m} L={L} C0={C0}")
        # single defects at random interior positions
        ratios=[]
        for trial in range(12):
            v=random.randint(3,m-3)  # 0-based index into E (E[v]=E_{v+1})
            for delta in (+1,-1):
                E2=E0[:]; E2[v]=min(max(1,E2[v]+delta),L)
                # ensure nondecreasing? defect may break monotonicity -> sigma_count returns -1 if gv<0; skip those
                C2=sigma_count(E2)
                if C2>0: ratios.append(C2/C0)
        if ratios:
            print(f"   single-defect C'/C: min={min(ratios):.4f} max={max(ratios):.4f} mean={sum(ratios)/len(ratios):.4f} n={len(ratios)}")
