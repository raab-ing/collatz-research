"""sig_trunc_rate.py — (a) sigma-truncation error vs H,m;
(b) pinned O(1/L) expansion fit on irrational walk (k-uniform object).
"""
import math, numpy as np
from numba import njit

RHO=math.log(2)/math.log(3); ALPHA=1.0/RHO

def E_list(k,d,L,m):
    E=[]
    for v in range(1,m+1):
        num=k*(v-1); Dv=(num+d-1)//d
        if v==1: Dv=max(Dv,1)
        E.append(min(Dv,L))
    return E

def sigma_count_H(k,d,L,m,H):
    """count paths staying sigma<=H throughout (drop sp>H each step)."""
    E=E_list(k,d,L,m); f=[0.0]*(H+1); f[0]=1.0
    for v in range(1,m):
        gv=E[v]-E[v-1]
        # f'[sp]=sum_{s>=sp-gv+1} f[s], sp in 0..min(maxs+gv-1,H)
        # suffix sums
        suff=np.zeros(H+gv+3)
        # arr[s]=f[s] for s<=H
        arr=np.zeros(H+gv+3); arr[:H+1]=f
        for i in range(len(arr)-2,-1,-1): suff[i]=suff[i+1]+arr[i]
        nf=np.zeros(H+1)
        hi=min(H, H+gv-1)
        for sp in range(0,hi+1):
            lo=max(0,sp-gv+1)
            nf[sp]=suff[lo]
        f=nf
    return float(f.sum())

def sigma_count_full(k,d,L,m):
    E=E_list(k,d,L,m); f={0:1}
    for v in range(1,m):
        gv=E[v]-E[v-1]; maxs=max(f)
        arr=[0]*(maxs+gv+2)
        for s,c in f.items(): arr[s]=c
        suff=[0]*(len(arr)+1)
        for i in range(len(arr)-1,-1,-1): suff[i]=suff[i+1]+arr[i]
        nf={}
        for sp in range(0,maxs+gv):
            lo=max(0,sp-gv+1); c=suff[lo]
            if c: nf[sp]=c
        f=nf
        if not f: return 0.0
    return float(sum(f.values()))

print("=== truncation: C_H/C vs H,sqrt(m) ===")
for (k,d) in [(149,94),(233,147),(317,200)]:
    for s in [3]:
        L=k-1-s; m=d-2
        C=sigma_count_full(k,d,L,m)
        print(f"({k},{d}) m={m} sqrt(m)={math.sqrt(m):.1f}")
        for H in [int(math.sqrt(m)*0.7),int(math.sqrt(m)),int(math.sqrt(m)*1.5),int(math.sqrt(m)*2),int(math.sqrt(m)*3)]:
            CH=sigma_count_H(k,d,L,m,H)
            print(f"   H={H:4d} ({H/math.sqrt(m):.2f}sqrtm): C_H/C={CH/C:.6f} relerr={1-CH/C:.2e}")

# (b) pinned O(1/L) on irrational walk: q_n(0,J)*n^1.5/V_asc(y) vs 1/n
# reuse killed_pinned_dp approach but numba for n up to ~4000
@njit(cache=True)
def pinned_dp(nmax, rho):
    """return dist rows at checkpoints; q_n(J)."""
    CHK=np.array([500,1000,2000,4000],dtype=np.int64)
    CHK=CHK[CHK<=nmax]
    W=nmax+2
    dist=np.zeros(W); dist[0]=1.0
    ci=0
    out_rows=np.zeros((len(CHK),W))
    out_surv=np.zeros(len(CHK))
    for t in range(1,nmax+1):
        nd=np.zeros(W)
        nd[0]=(1-rho)*dist[0]
        nd[1:t+1]=rho*dist[0:t]+(1-rho)*dist[1:t+1]
        b=int(math.floor(t*rho))+1   # x=0: j_t >= floor(t rho)+1
        if b>0:
            nd[:min(b,t+2)]=0.0
        dist=nd
        if ci<len(CHK) and t==CHK[ci]:
            out_rows[ci]=dist.copy(); out_surv[ci]=dist.sum(); ci+=1
    return out_rows,out_surv,CHK,dist

def V_asc(x):
    v=np.load('scratch/V_renewal_grid.npy'); return float(np.interp(x,v[0],v[1]))

print("\n=== pinned O(1/n): q_n(0,J)*n^1.5/V_asc(y)/g_n vs 1/n ===")
rho=RHO
nmax=4000
rows,surv,chk,dist=pinned_dp(nmax,rho)
# for each checkpoint n, endpoint J near n*rho (y=O(1)); compute ratio
for ci,n in enumerate(chk):
    base=n*rho
    # y = J - n*rho ; pick J=round(base)+small
    line=f"n={n}: "
    for y in [0.5,1.5,3.0,6.0]:
        J=int(round(y+base))
        if J<0 or J>=rows.shape[1]: continue
        q=rows[ci,J]
        if q<=0: continue
        # clearance y_actual = J - n*rho (the reachable value)
        ya=J-n*rho
        g=math.exp(-ya*ya/(2*rho*(1-rho)*n))
        val=q*(n**1.5)*g/V_asc(ya)
        line+=f" y={ya:+.2f}:{val:.4f}"
    print(line)
