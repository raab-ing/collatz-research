"""sig_clearance.py — verify sigma_v ~ alpha*(V_{u_v}-1) and excursion structure
by exact enumeration on a small record; also test truncation error scaling.
"""
import math, itertools, cmath
from fractions import Fraction

RHO=math.log(2)/math.log(3); ALPHA=1.0/RHO

def E_list(k,d,L,m):
    E=[]
    for v in range(1,m+1):
        num=k*(v-1); Dv=(num+d-1)//d
        if v==1: Dv=max(Dv,1)
        E.append(min(Dv,L))
    return E

# small record (27,17), s=3: L=23,w0=15,m=15. Enumerate sigma paths via recursion.
k,d,s=27,17,3
L=k-1-s; w0=d-2; m=w0
E=E_list(k,d,L,m)
g=[E[v]-E[v-1] for v in range(1,m)]  # g_v v=1..m-1
print("E=",E); print("g=",g)

# enumerate all sigma paths sigma_1..sigma_m
paths=[]
def rec(v,sig,acc):
    if v==m:
        paths.append(acc+[sig]); return
    gv=g[v-1]  # transition v->v+1 uses g_v = E[v]-E[v-1]? careful 0-based
    # actually g list index: g[v-1] = E[v]-E[v-1] = E_{v+1}-E_v for v in 1..m-1
    for sp in range(0,sig+gv):
        rec(v+1,sp,acc+[sig])
# build properly: sigma_1=0; for v=1..m-1 transition uses g_v=E_{v+1}-E_v
def rec2(sig, v, acc):
    # acc holds sigma_1..sigma_v ; v is current index (1-based), acc[-1]=sigma_v
    if v==m:
        paths.append(list(acc)); return
    gv=E[v]-E[v-1]  # E_{v+1}-E_v, 0-based E[v]=E_{v+1}, E[v-1]=E_v
    for sp in range(0, sig+gv):
        rec2(sp, v+1, acc+[sp])
rec2(0,1,[0])
print("num sigma paths =",len(paths))

# for each path compute u_v = E_v - sigma_v, V_{u_v} = w - t*rho at up-step time u_v
# w at time u_v = v (after v-th up-step); pre-step w=v-1 at time u_v-1.
# clearance V_{u_v -1} = (v-1) - (u_v-1)*rho  [pre-step height used by twist]
# also post-step V_{u_v} = v - u_v*rho.
print("\n path : sigma_seq -> u_seq ; check sigma ~ alpha*(V_post -1)?")
import statistics
ratios=[]
for p in paths[:2000]:
    us=[E[v]-p[v] for v in range(m)]  # u_v = E_v - sigma_v, v=0..m-1 -> E[v]=E_{v+1}? careful
    # E list is E_1..E_m (0-based index v -> E_{v+1}); sigma p[v] is sigma_{v+1}
    # redo: sigma_{v} (1-based) = p[v-1]; E_v (1-based) = E[v-1]; u_v = E_v - sigma_v
    us=[E[v-1]-p[v-1] for v in range(1,m+1)]
    # V_post at up-step v: w=v, t=u_v -> V = v - u_v*rho
    for v in range(1,m+1):
        uv=us[v-1]; Vpost=v-uv*RHO
        sig=p[v-1]
        # predicted sigma ~ alpha*(Vpost-1)?
        pred=ALPHA*(Vpost-1)
        if v>=3 and Vpost>0.5:
            ratios.append(sig/pred if pred!=0 else 0)
print("median sigma/[alpha(Vpost-1)] =", statistics.median(ratios), " mean=",statistics.mean(ratios))
# print one full path detail
p=paths[0]
us=[E[v-1]-p[v-1] for v in range(1,m+1)]
print("\nexample path sigma:",p)
print("u_v:",us)
for v in range(1,m+1):
    uv=us[v-1]; Vpost=v-uv*RHO; Vpre=(v-1)-(uv-1)*RHO
    print(f"  v={v:2d} sig={p[v-1]:2d} u={uv:2d} E={E[v-1]:2d} Vpost={Vpost:6.3f} Vpre={Vpre:6.3f} alpha(Vpost-1)={ALPHA*(Vpost-1):6.3f}")
