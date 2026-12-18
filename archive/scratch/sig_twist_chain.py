"""sig_twist_chain.py — verify D (twisted pinned count) in sigma-chain form.

C = # sigma-paths: sigma_1=0, sigma_{v+1} in [0, sigma_v + g_v - 1], v=1..m-1.
Each sigma-path <-> unique positive path w; v-th up-step at time u_v = E_v - sigma_v,
pre-step clearance V_{u_v-1} = (v-1) - (u_v-1)*rho.

Twist (up-step form): F = prod_{v=1..m} exp(-i*theta*3^{-V_{u_v-1}}), theta=2pi/27.
=> D = sum over sigma-paths of prod_v a_v(sigma_v),  a_v(sigma) = exp(-i*theta*3^{-Vv(sigma)})
   Vv(sigma) = (v-1) - (E_v - sigma - 1)*rho.

Compare vs independent twisted rat_ballot DP (up-step twist on (L,w0) paths).
"""
import math, cmath, json

RHO = math.log(2)/math.log(3)   # = 1/alpha = log_3 2 ~ 0.6309297536
THETA = 2*math.pi/27

def E_list(k,d,L,m):
    E=[]
    for v in range(1,m+1):
        num=k*(v-1); Dv=(num+d-1)//d
        if v==1: Dv=max(Dv,1)
        E.append(min(Dv,L))
    return E

def sigma_count_twisted(k,d,L,m, which=('all','bulk'), ret_D=False):
    """DP over sigma carrying complex twisted mass.
    which='all': weight every sigma_v for v=1..m
         'bulk': weight v=2..m-1 (exclude endpoints)
         'none': untwisted count C (real).
    """
    E=E_list(k,d,L,m)
    # f: dict sigma -> complex mass (path count with twist product so far)
    f={0:1+0j}
    # weight for state sigma at index v (1-based) uses E_v = E[v-1]
    def aval(v,sigma):
        Ev=E[v-1]
        uv=Ev-sigma
        V=(v-1)-(uv-1)*RHO
        return cmath.exp(-1j*THETA*(3.0**(-V)))
    # apply weight for v=1 (sigma_1=0) if 'all'
    if which=='all':
        f={0: aval(1,0)}
    for v in range(1,m):
        gv=E[v]-E[v-1]   # E_{v+1}-E_v
        maxs=max(f)
        # suffix sums of complex masses
        arr=[0j]*(maxs+gv+2)
        for s,c in f.items(): arr[s]=c
        suff=[0j]*(len(arr)+1)
        for i in range(len(arr)-1,-1,-1):
            suff[i]=suff[i+1]+arr[i]
        nf={}
        for sp in range(0, maxs+gv):
            lo=max(0,sp-gv+1)
            c=suff[lo]
            if c!=0:
                w=1+0j
                if which=='all' and (v+1)<=m:
                    w=aval(v+1,sp)
                elif which=='bulk' and 2<=(v+1)<=m-1:
                    w=aval(v+1,sp)
                nf[sp]=c*w
        f=nf
        if not f: break
    D=sum(f.values())
    if ret_D: return D,f,E
    return D

def sigma_count_C(k,d,L,m):
    """untwisted count"""
    E=E_list(k,d,L,m); f={0:1}
    for v in range(1,m):
        gv=E[v]-E[v-1]
        maxs=max(f)
        arr=[0]*(maxs+gv+2)
        for s,c in f.items(): arr[s]=c
        suff=[0]*(len(arr)+1)
        for i in range(len(arr)-1,-1,-1): suff[i]=suff[i+1]+arr[i]
        nf={}
        for sp in range(0,maxs+gv):
            lo=max(0,sp-gv+1)
            c=suff[lo]
            if c: nf[sp]=c
        f=nf
        if not f: break
    return sum(f.values())

def rat_ballot_twist(k,d,L,w0, mode='up'):
    """twisted ballot DP on rational boundary. Returns complex D.
    mode='up': up-step twist prod exp(-i*theta*3^{-V_{t-1}}) at each up-step t.
    mode='pos': position twist prod_{q=0}^{L-1} exp(-i*(pi/18)*3^{-V_q}).
    """
    TH2=math.pi/18
    # dp[w] = complex mass at time t (after t steps)
    dp={0:1+0j}
    for t in range(1,L+1):
        nd={}
        for w,c in dp.items():
            # stay -> w (pre-step weight w, time t-1)
            if k*w > (t-1)*d:   # constraint at time t-1? need care
                pass
            # transitions: from (t-1,w) to (t,w) stay, or (t,w+1) up
            # allowed if k*nw > t*d for the NEW state? rat_ballot checks k*nw > t*d on arrival.
            # stay: nw=w, need k*w > t*d
            if k*w > t*d:
                f=1+0j
                if mode=='pos':
                    V=w-(t-1)*RHO
                    f=cmath.exp(-1j*TH2*(3.0**(-V)))
                nd[w]=nd.get(w,0)+c*f
            # up: nw=w+1, need k*(w+1) > t*d
            if k*(w+1) > t*d:
                f=1+0j
                if mode=='pos':
                    V=w-(t-1)*RHO
                    f=cmath.exp(-1j*TH2*(3.0**(-V)))
                elif mode=='up':
                    V=w-(t-1)*RHO
                    f=cmath.exp(-1j*THETA*(3.0**(-V)))
                nd[w+1]=nd.get(w+1,0)+c*f
        dp=nd
    return dp.get(w0,0)

# NOTE on rat_ballot constraint timing: original rat_ballot_dp checks k*nw > t*d
# on arrival at time t (nw = new w). My twist version mirrors that.

RECS=[(27,17),(46,29),(65,41),(149,94),(233,147),(317,200),(401,253)]
print("=== sigma-twist vs rat_ballot-twist ===")
for k,d in RECS:
    for s in [3,5,8]:
        L=k-1-s; w0=d-2; m=w0
        if L<=0 or w0<=0: continue
        C=sigma_count_C(k,d,L,m)
        for which in ['all','bulk']:
            D=sigma_count_twisted(k,d,L,m,which=which)
            Du=rat_ballot_twist(k,d,L,w0,'up')
            Dp=rat_ballot_twist(k,d,L,w0,'pos')
            # Phi should be D/C ~ Du/C (up-twist) ; also check pos twist relation
            print(f"({k},{d}) s={s} L={L}: C={C:.3e}")
            print(f"   sigma[{which}] D={D:.6f}  Du={Du:.6f}  Dp={Dp:.6f}  Du/C={Du/C:.6f}")
        print()
