"""det_rate_probe.py — measure the pinned-count asymptotic ratio and its 1/L rate.

C(L,w0) = ballot count.  Target:  C = mu^L L^{-3/2} G(x_L) (1 + c/L + ...)
with G(x) = u_c^{-x} V_asc(x)  (profile Pi), x_L = w0 - L*rho = m - L*rho.

We compute C exactly via the sigma DP (O(m * sigma_range)) for records,
form  M_L = C * L^{3/2} / (mu^L * Pi(x_L)),  and study M_L vs 1/L.
Also compute the 'bare' G_hat = C L^{3/2}/mu^L to see the profile directly.
"""
import math, json, os
import numpy as np

RHO = math.log(2)/math.log(3)
ALPHA = 1.0/RHO
H2 = -(RHO*math.log(RHO)+(1-RHO)*math.log(1-RHO))/math.log(2)
MU = 2.0**H2
LOGMU = math.log(MU)
UC = RHO/(1-RHO)          # u_c = rho/(1-rho)
LOGUC = math.log(UC)

_SCR = os.path.dirname(os.path.abspath(__file__))
_v = np.load(os.path.join(_SCR,'V_renewal_grid.npy'))
_VX, _VY = _v[0], _v[1]
def V_asc(x):
    return float(np.interp(x, _VX, _VY))

def deadlines(k,d,L,m):
    E=[]
    for v in range(1,m+1):
        num=k*(v-1); Dv=(num+d-1)//d
        if v==1: Dv=max(Dv,1)
        E.append(min(Dv,L))
    return E

def sigma_count_log(k,d,L,m):
    """exact integer sigma DP -> (logC, dist). Returns logC."""
    E=deadlines(k,d,L,m)
    g=[E[v]-E[v-1] for v in range(1,m)]   # m-1 gaps
    f={0:1}; logscale=0.0
    for gv in g:
        if not f: return -1e300
        maxs=max(f)
        arr=[0]*(maxs+gv+2)
        for s,c in f.items(): arr[s]=c
        suff=[0]*(len(arr)+1)
        for i in range(len(arr)-1,-1,-1): suff[i]=suff[i+1]+arr[i]
        nf={}
        for sp in range(0,maxs+gv):
            lo=max(0,sp-gv+1)
            if suff[lo]>0: nf[sp]=suff[lo]
        f=nf
        mx=max(f.values())
        if mx>1e200:
            f={s:c/mx for s,c in f.items()}; logscale+=math.log(mx)
    C=sum(f.values())
    return logscale+math.log(C)

def record_d(k):
    """find d for record k: d = round(k*rho) works for these records."""
    return int(round(k*RHO))

# a list of records (k,d) spanning decades; use known convergents
RECS=[]
for k in [27,46,65,149,233,317,401,485,5755,7863,8917,9971,11025,12079,13133,14187,15241,16295,17349,18403,19457,20511,21565,22619,23673,24727,301994,75235,125743]:
    d=record_d(k)
    # sanity: k should be ~ ceil(d*alpha); verify d/k ~ rho
    if abs(d/k - RHO) < 0.01:
        RECS.append((k,d))
RECS=sorted(set(RECS))
print("records used:", RECS[:5], "...", RECS[-3:], " n=",len(RECS))

print(f"\nrho={RHO:.10f} mu={MU:.10f} u_c={UC:.10f} logmu={LOGMU:.10f}")
print(f"{'k':>8} {'L':>7} {'s':>2} {'x_L':>8} {'logC':>12} {'M_L':>10} {'1/M_Lfit':>9}")
rows=[]
for s in [3,5,8]:
    print(f"--- s={s} ---")
    for k,d in RECS:
        L=k-1-s; m=d-2
        if L<=0 or m<=0 or m>L: continue
        logC=sigma_count_log(k,d,L,m)
        if logC<-1e200: continue
        xL = m - L*RHO
        # Pi(x) = u_c^{-x} V_asc(x)
        Pi = math.exp(-xL*LOGUC)*V_asc(xL)
        # M_L = C L^{3/2} / (mu^L Pi) = exp(logC +1.5logL - L logmu - logPi)
        logPi = -xL*LOGUC + math.log(V_asc(xL))
        M_L = math.exp(logC + 1.5*math.log(L) - L*LOGMU - logPi)
        rows.append((s,L,k,xL,M_L,logC))
        if k in [5755,7863,8917,9971,11025,20511,22619,301994] or k<600:
            print(f"{k:8d} {L:7d} {s:2d} {xL:8.4f} {logC:12.1f} {M_L:10.5f}")

# fit M_L = M_inf + c/L for each s on large records
print("\n=== fit M_L = M_inf + c1/L (+c2/L^2) per s, large L ===")
import numpy as np
for s in [3,5,8]:
    sub=[r for r in rows if r[0]==s and r[1]>3000]
    if len(sub)<4: 
        sub=[r for r in rows if r[0]==s]
    x=np.array([1.0/r[1] for r in sub]); y=np.array([r[4] for r in sub])
    A=np.vstack([np.ones_like(x),x]).T
    coef,res,_,_=np.linalg.lstsq(A,y,rcond=None)
    pred=A@coef
    maxres=np.max(np.abs(y-pred))
    # also 3-param
    A3=np.vstack([np.ones_like(x),x,x*x]).T
    c3,_,_,_=np.linalg.lstsq(A3,y,rcond=None)
    r3=np.max(np.abs(y-A3@c3))
    print(f"s={s}: n={len(sub)} M_inf={coef[0]:.6f} c1={coef[1]:.4f} maxres2={maxres:.2e} | 3par M={c3[0]:.6f} c1={c3[1]:.3f} c2={c3[2]:.1f} maxres3={r3:.2e}")
    print(f"    L range {sub[0][1]}..{sub[-1][1]}, M_L range {y.min():.4f}..{y.max():.4f}")

# Save rows for later
with open(os.path.join(_SCR,'det_rate_rows.json'),'w') as f:
    json.dump([{'s':r[0],'L':r[1],'k':r[2],'xL':r[3],'M_L':r[4],'logC':r[5]} for r in rows],f)
print("\nwrote det_rate_rows.json")
