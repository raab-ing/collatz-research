"""detpllt_probe9.py — sigma distribution at time m-F_s and tail decomposition.
Check: is typical sigma ~sqrt(m) or O(1)? Does tail binom(h,F_s) give m^{F_s/2}?
Record (401,253): m=251. F_s for s=7 is 3.
"""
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

def sigma_dp_traj(E):
    """return list of dist dicts at each v (v=1..m), sigma->count."""
    m=len(E); dists=[{0:1}]
    f={0:1}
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
        f=nf; dists.append(f)
    return dists

k,d,s=401,253,7
L=k-1-s; m=d-2
E=E_list(k,d,L,m)
Fs=int(math.floor((s+1)*RHO))-2
print(f"m={m} L={L} F_s={Fs}")
g=[E[v]-E[v-1] for v in range(1,m)]
print("g tail (last 12):",g[-12:])
print("g head (first 12):",g[:12])
dists=sigma_dp_traj(E)
# distribution at v=m-Fs (index m-Fs in dists? dists[v-1] is dist at step v)
for vv in [m-Fs-2,m-Fs-1,m-Fs,m-2,m-1]:
    dd=dists[vv-1] if vv-1<len(dists) else dists[-1]
    tot=sum(dd.values()); mx=max(dd)
    # weighted mean
    mean=sum(s*c for s,c in dd.items())/tot
    # effective sigma scale: sqrt of second moment
    var=sum((s-mean)**2*c for s,c in dd.items())/tot
    print(f"v={vv}: total={tot:.3e} maxsigma={mx} mean={mean:.2f} sd={math.sqrt(var):.2f}")
# verify tail decomposition: C = sum_h F_{m-Fs}(h)*tailmult(h)
# tailmult from height h over remaining (m - (m-Fs)) = Fs steps with actual g's
# just check total consistency
print("C total:",sum(dists[-1].values()))
