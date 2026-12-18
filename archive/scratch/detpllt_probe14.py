"""detpllt_probe14.py — (a) sigma marginal at several v for big record (stationarity/quasi-periodic check);
(b) precise c_s quadratic fit in x_s*; (c) verify F_s=floor((s+1)rho)-2 symbolically vs all s."""
import math, json
import numpy as np
RHO=math.log(2)/math.log(3); ALPHA=1/RHO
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
f={0:1.0}; snaps={}
cps={m//8,m//4,3*m//8,m//2,5*m//8,3*m//4,7*m//8,m-1}
for v in range(1,m):
    gv=E[v]-E[v-1]; maxs=max(f)
    if maxs>300: maxs=300
    arr=[0.0]*(maxs+gv+2)
    for sg,c in f.items():
        if sg<=maxs: arr[sg]=c
    suff=[0.0]*(len(arr)+1)
    for i in range(len(arr)-1,-1,-1): suff[i]=suff[i+1]+arr[i]
    nf={}
    for sp in range(0,maxs+gv):
        lo=max(0,sp-gv+1); c=suff[lo]
        if c: nf[sp]=c
    f=nf
    if v%97==0:
        tot=sum(f.values()); f={sg:c/tot for sg,c in f.items()}
    if v in cps: snaps[v]=dict(f)
print("sigma marginal P(0),P(1),P(2),P(3),mean at checkpoints:")
for v in sorted(snaps):
    dd=snaps[v]; tot=sum(dd.values()); dd={sg:c/tot for sg,c in dd.items()}
    mean=sum(sg*c for sg,c in dd.items())
    print(f"  v={v:5d} ({v/m:.3f}m): P0={dd.get(0,0):.4f} P1={dd.get(1,0):.4f} P2={dd.get(2,0):.4f} P3={dd.get(3,0):.4f} mean={mean:.4f}")

# (b) c_s quadratic fit
dd=json.load(open('det_record_rows.json'))
bys={}
for r in dd: bys.setdefault(r['s'],[]).append(r)
xs=[];cs=[]
for s in sorted(bys):
    rows=[r for r in bys[s] if r['k']>=22619]
    if len(rows)<3: continue
    L=np.array([r['L'] for r in rows],float); Mn=np.array([r['M_over_NORM'] for r in rows])
    x=1.0/L; A=np.vstack([np.ones_like(x),x]).T
    K,c=np.linalg.lstsq(A,Mn,rcond=None)[0]
    xs.append(RHO*(s+1)-2); cs.append(c)
xs=np.array(xs);cs=np.array(cs)
# fit c = a*x^2+b*x+c0
A2=np.vstack([xs**2,xs,np.ones_like(xs)]).T
coef,res,_,_=np.linalg.lstsq(A2,cs,rcond=None)
print("\nc_s ~ a x^2 + b x + c0: a,b,c0 =",coef," rms=",np.sqrt(np.mean((A2@coef-cs)**2)))
# also vs s directly
ss=np.array(sorted(bys.keys()))
cs2=[]
for s in ss:
    rows=[r for r in bys[s] if r['k']>=22619]
    if len(rows)<3: cs2.append(np.nan); continue
    L=np.array([r['L'] for r in rows],float); Mn=np.array([r['M_over_NORM'] for r in rows])
    x=1.0/L; A=np.vstack([np.ones_like(x),x]).T
    cs2.append(np.linalg.lstsq(A,Mn,rcond=None)[0][1])
print("c_s vs s:",list(zip(ss,np.round(cs2,2))))
# (c) F_s check
print("\nF_s = floor((s+1)rho)-2:",[int(math.floor((s+1)*RHO))-2 for s in range(3,16)])
