"""cfe_iterate2.py — iterate period-d g-word q times on sigma in [0,H];
measure log Z_q vs q: fit logZ = q*logLam - kappa*log(q*p) + c.
Use float64 with per-step rescaling; H=60.
"""
import numpy as np, math

def period_g(k,d):
    E=[0]*(d+2)
    for v in range(1,d+2):
        num=k*(v-1); E[v]=(num+d-1)//d
        if v==1: E[v]=max(E[v],1)
    return [E[v+1]-E[v] for v in range(1,d+1)]  # transitions v=1..d  (period d)

def step_matrix(gv,H):
    n=H+1
    A=np.zeros((n,n))
    # f'[sp]=sum_{s: sp<=s+gv-1} f[s] = sum_{s>=sp-gv+1} f[s]
    # build via suffix: A[sp,s]=1 iff sp<=s+gv-1
    for s in range(n):
        hi=min(s+gv-1,H)
        for sp in range(0,hi+1):
            A[sp,s]=1.0
    return A

def run(k,d,H=60,qmax=8):
    g=period_g(k,d)
    p=len(g)
    # period matrix
    M=np.eye(H+1)
    for gv in g: M=step_matrix(gv,H)@M
    # Z_q = sum(M^q e0); rescale
    e0=np.zeros(H+1); e0[0]=1.0
    f=e0.copy(); logZ=0.0; Zs=[]
    for q in range(qmax):
        f=M@f
        z=f.sum()
        # rescale
        mx=f.max()
        f=f/mx
        logZ+=math.log(mx)+math.log(z/mx)  # careful: z computed before rescale
        # actually z = sum before rescale; mx=max before rescale
        Zs.append(math.log(z))
    # redo cleanly: accumulate log of total
    f=e0.copy(); logs=[]; acc=0.0
    for q in range(qmax):
        f=M@f
        z=float(f.sum())
        mx=float(f.max())
        f=f/mx
        acc+=math.log(mx)
        logs.append(acc+math.log(z/mx))
    print(f"k={k} d={d} p={p} H={H}: logZ_q per period:")
    for q,lv in enumerate(logs):
        print(f"   q={q+1}: logZ={lv:.4f}  per-step={(lv)/( (q+1)*p ):.5f}")
    # fit: logZ_q = q*logLam_p - kappa*log(q*p)+c ; try kappa grid
    lams=[]
    for kap in [0,0.5,1.0,1.5,2.0]:
        # check if (logZ_q + kap*log(q*p)) is ~ linear in q with slope logLam
        xs=np.array([q+1 for q in range(qmax)],float)
        ys=np.array([logs[q]+kap*math.log((q+1)*p) for q in range(qmax)])
        # linear fit ys = a + b*x
        A=np.vstack([np.ones_like(xs),xs]).T
        coef,res,_,_=np.linalg.lstsq(A,ys,rcond=None)
        pred=A@coef
        rms=np.sqrt(np.mean((ys-pred)**2))
        lams.append((kap,coef[1],rms))
    print("   fit (kappa, slope=logLam_period, rms):")
    for kap,sl,rms in lams: print(f"      kap={kap}: logLam_p={sl:.4f} rms={rms:.4f}  Lam/step={math.exp(sl/p):.5f}")

run(149,94,H=60,qmax=8)
run(233,147,H=60,qmax=8)
