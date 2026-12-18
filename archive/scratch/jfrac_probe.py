"""J-fraction / staircase-sandwich probe (Route A sub-task 2+3).

Checks from Jfraction_survival_memo.md section 6:
 1. Swap monotonicity (L2): exact enumeration, adjacent delta swap 01->10
    raises B => survival probability decreases weakly.
 2. Periodic sandwich: P_{x-D}^{per}(tau>n) <= P_x^{sturm}(tau>n) <= P_{x+D}^{per}(tau>n)
    where 'per' = survival under rational-slope boundary floor(t*p/q - x')+1.
 3. Dwass-Takacs ballot identity on the annealed (exchangeable) skeleton:
    P_L(tau>n) = sum_{m>n} (L/m) P(S_m = -L)  for symmetric lazy walk.
 4. Local-time identity: P_x(tau>n) = E^Q[rho^{N_n}] (killed-DP check).

DP: w_t ~ Bin(t,rho) walk, survival iff w_t >= B_t for all t<=n.
Boundary B_t = floor(t*slope - x)+1 for general slope (rho=sturmian, p/q=periodic).
"""
import math, numpy as np, itertools, time
from numba import njit

RHO=1.0/math.log2(3.0)

@njit(cache=True)
def surv_slope_run(slope, x, N, checkpoints):
    """P(survive w_t >= floor(t*slope - x)+1 for all t<=n) at checkpoints.
    w_t ~ Bin(t,RHO) walk (increments +1 w.p. RHO). Boundary uses `slope`.
    Returns array of survival probs at each checkpoint n."""
    d0=np.zeros(N+2); d1=np.zeros(N+2)
    d0[0]=1.0
    out=np.zeros(len(checkpoints)); ci=0
    omr=1.0-RHO
    for t in range(1,N+1):
        b=int(math.floor(t*slope-x))+1
        d1[0]=omr*d0[0] if 0>=b else 0.0
        for u in range(1,t+1):
            vv=omr*d0[u]+RHO*d0[u-1]
            d1[u]=vv if u>=b else 0.0
        if t+1<N+2: d1[t+1]=0.0
        d0,d1=d1,d0
        if ci<len(checkpoints) and t==checkpoints[ci]:
            s=0.0
            for u in range(0,t+1): s+=d0[u]
            out[ci]=s; ci+=1
    return out

# ---------- 1. swap monotonicity, exact enumeration ----------
def enum_survival(delta, eps_path):
    """For a given delta-word (boundary increments) and eps-path, check survival.
    Boundary B_t = sum_{s<t} delta_s  (B_0=0); survival iff w_t >= B_t + c?
    We use the formulation: survival iff E_t = sum_{s<=t} eps_s >= B_t - L.
    Here we test: P over eps-paths of survival for two delta-words differing by one swap."""
    pass

def swap_test(nmax=14):
    """Exact: for each pair of delta-words of length n differing by adjacent swap
    (0,1)->(1,0) at positions (i,i+1), verify surv prob doesn't increase.
    Survival event for eps-path e_1..e_n: w_t=sum_{s<=t}e_s >= B_t for all t,
    where B_t = cumulative boundary. We parametrize boundary directly:
    choose B_t = number of '1's among delta_1..delta_{t-1} (staircase), survival iff
    w_t >= B_t - x0 for fixed offset. To keep it clean we test the INEQUALITY direction:
    if B'_t >= B_t for all t then P(surv B') <= P(surv B).
    Enumerate all delta words with given weight m, all eps paths, compare."""
    # Simpler concrete test of (L2): two boundaries B,B' with B'_t>=B_t pointwise.
    # B_t = min(t, m)  (all-ones-first) vs B'_t = max(0, m-n+t) (all-ones-last)?
    # Actually test: for random pairs of monotone integer staircases with B' >= B pointwise,
    # survival prob (over eps~Bern(rho) iid) is <=.
    rng=np.random.default_rng(0)
    n=12; trials=2000; viol=0
    rho=RHO
    # precompute all eps paths probs? 2^12=4096 paths - feasible
    eps_paths=np.array(list(itertools.product([0,1],repeat=n)),dtype=np.int8)
    # weight each path by rho^{#1}(1-rho)^{#0}
    w=np.array([rho**e.sum()*(1-rho)**(n-e.sum()) for e in eps_paths])
    wsum_path=np.cumsum(eps_paths,axis=1)  # w_t for t=1..n
    def surv_prob(B):
        # B[t] boundary at time t (t=1..n); survive iff w_t >= B_t
        ok=np.all(wsum_path>=B[None,:],axis=1)
        return float(w[ok].sum())
    for _ in range(trials):
        # random staircase B: B_t nondecreasing, increments 0/1, B_n<=n
        m=rng.integers(0,n+1)
        # random monotone path of m ones among n positions
        pos=np.sort(rng.choice(n,size=m,replace=False)) if m>0 else np.array([],dtype=int)
        delta=np.zeros(n,dtype=int); delta[pos]=1
        B=np.cumsum(delta)  # B_t = #ones up to time t -> boundary at time t is cumsum up to t-1?
        # use B_t = cumsum(delta)[t-1] i.e. ones strictly before t
        Bt=np.concatenate([[0],np.cumsum(delta)[:-1]])
        # perturb: move one '1' later (swap 1,0 -> 0,1 raises B? check both)
        ones=np.where(delta==1)[0]; zeros=np.where(delta==0)[0]
        if len(ones)==0 or len(zeros)==0: continue
        i=rng.choice(ones); j=rng.choice(zeros)
        if j<i: i,j=j,i  # ensure i<j? we want adjacent-ish; just do general move
        d2=delta.copy(); d2[i]=0; d2[j]=1
        B2t=np.concatenate([[0],np.cumsum(d2)[:-1]])
        # determine if B2 >= B pointwise
        if np.all(B2t>=Bt):
            p1,p2=surv_prob(Bt),surv_prob(B2t)
            if p2>p1+1e-12: viol+=1; print('VIOLATION B2>=B but surv increased',p1,p2)
        elif np.all(B2t<=Bt):
            p1,p2=surv_prob(Bt),surv_prob(B2t)
            if p2<p1-1e-12: viol+=1; print('VIOLATION B2<=B but surv decreased',p1,p2)
    print(f'swap monotonicity: {trials} trials, violations={viol}')

# ---------- 3. Dwass-Takacs annealed check ----------
def annealed_walk_check(L=3, n=200):
    """Symmetric lazy walk: increments +1,-1 w.p. a=rho(1-rho) each, 0 w.p. 1-2a.
    Started at height L, killed at <=0. Dwass-Takacs:
      P_L(tau>n) = sum_{m>n} (L/m) P(S_m = -L)
    where S_m = sum of m iid increments (mean 0). Verify vs DP."""
    a=RHO*(1-RHO)
    # P(S_m=-L): trinomial-ish. S_m = (#up)-(#down), #up+#down+#stay=m.
    # = sum_k P(Bin(m, 2a/(1))... ) - easier: P(S_m=-L)=sum_j P(U=j,D=j+L,rest stay)
    # U,D ~ Multinomial(m; a,a,1-2a). P(U=j,D=j+L)= m!/(j!(j+L)!(m-2j-L)!) a^{2j+L}(1-2a)^{m-2j-L}
    from math import comb, factorial
    def pSm(m,L):
        # P(S_m = -L): need #down - #up = L
        tot=0.0
        for j in range(0,(m-L)//2+1):
            k=j+L  # down=j+L, up=j
            if 2*j+L>m: break
            stay=m-2*j-L
            tot+=math.factorial(m)/(math.factorial(j)*math.factorial(k)*math.factorial(stay))*a**(2*j+L)*(1-2*a)**stay
        return tot
    # DP survival for height-L start of the annealed walk
    # state = position (height), increments +1/-1/0
    N=n
    dist={L:1.0}
    surv=[]
    for t in range(1,N+1):
        nd={}
        for pos,p in dist.items():
            for d,pr in ((1,a),(-1,a),(0,1-2*a)):
                np_=pos+d
                if np_>=1:
                    nd[np_]=nd.get(np_,0.0)+p*pr
        dist=nd
        surv.append(sum(dist.values()))
    # Dwass sum
    dw=[]
    for t in range(1,N+1):
        s=0.0
        for m in range(t+1,t+60):
            s+=(L/m)*pSm(m,L)
        dw.append(s)
    print('annealed Dwass check (L=%d):'%L)
    for t in [10,50,100,150,200]:
        print(f'  n={t}: DP={surv[t-1]:.6e} Dwass~{dw[t-1]:.6e} ratio={surv[t-1]/dw[t-1] if dw[t-1]>0 else float("nan"):.4f}')

# ---------- main ----------
if __name__=='__main__':
    print('=== swap monotonicity ===')
    swap_test(12)
    print('\n=== periodic sandwich ===')
    # Sturmian baseline vs periodic slope p/q
    N=20000
    CH=np.array([5000,10000,20000])
    xs=[0.5,1.0,2.0]
    # convergents to rho: compute CF
    rho=RHO
    cf=[]; x=rho
    for _ in range(12):
        a=int(math.floor(x)); cf.append(a); x=1.0/(x-a) if x-a>1e-12 else 0
    # build convergents
    conv=[]; p0,p1=0,1; q0,q1=1,0
    for a in cf:
        p0,p1=p1,a*p1+p0; q0,q1=q1,a*q1+q0
        conv.append((p1,q1))
    print('CF convergents p/q to rho:',[(p,q,abs(p/q-rho)) for p,q in conv[:8]])
    # pick q ~ sqrt(N) ~ 141: find convergent near
    best=min(conv,key=lambda pq:abs(pq[1]-math.sqrt(N)))
    print('chosen periodic slope p/q =',best,'err',abs(best[0]/best[1]-rho))
    # run Sturmian
    t0=time.time()
    sturm={x:surv_slope_run(rho,x,N,CH) for x in xs}
    per={x:surv_slope_run(best[0]/best[1],x,N,CH) for x in xs}
    print(f'DP done {time.time()-t0:.0f}s')
    D=3
    print('\nSandwich check P_{x-D}^per <= P_x^sturm <= P_{x+D}^per:')
    for x in xs:
        for i,nn in enumerate(CH):
            lo=per[x-D][i] if (x-D) in per else None
            # need per at shifted x: run separately below
            pass
    # run periodic at shifted heights x+-D
    shifts=set()
    for x in xs: shifts.add(x-D); shifts.add(x+D)
    per_shift={xx:surv_slope_run(best[0]/best[1],xx,N,CH) for xx in shifts}
    for x in xs:
        print(f'x={x}:')
        for i,nn in enumerate(CH):
            lo=per_shift[x-D][i]; mid=sturm[x][i]; hi=per_shift[x+D][i]
            print(f'  n={nn}: P^per(x-D)={lo:.6e} <= P^sturm={mid:.6e} <= P^per(x+D)={hi:.6e}  bracket={"OK" if lo<=mid<=hi else "FAIL"}  gap_hi/lo={hi/lo:.3f}')
    print('\n=== annealed Dwass ===')
    annealed_walk_check(3,120)
