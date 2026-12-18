"""J-fraction probe part 2: fix sandwich (D=2, x>=2.5) and Dwass-Takacs annealed check."""
import math, numpy as np, time
from numba import njit

RHO=1.0/math.log2(3.0)

@njit(cache=True)
def surv_slope_run(slope, x, N, checkpoints):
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

def dwass_check(L=3, N=150, M=30000):
    """Annealed symmetric lazy walk: +1,-1 w.p. a=rho(1-rho), 0 w.p. 1-2a.
    P_L(tau>n) = sum_{m>n} (L/m) P(S_m=-L),  S free walk from 0.
    Compute P(S_m=-L) for all m<=M by free DP; survival DP for comparison."""
    a=RHO*(1-RHO); om=1-2*a
    # free walk DP: positions -M..M -> index pos+M
    W=2*M+3
    dist=np.zeros(W); dist[M]=1.0  # pos 0 at index M
    pSm=np.zeros(M+1)  # pSm[m]=P(S_m=-L)
    for m in range(1,M+1):
        nd=np.zeros(W)
        # nd[pos] = a*dist[pos-1] + om*dist[pos] + a*dist[pos+1]
        nd[1:W-1]=a*dist[0:W-2]+om*dist[1:W-1]+a*dist[2:W]
        dist=nd
        pSm[m]=dist[M-L]
    # survival DP: start at L, kill <1  (equiv. start 0 kill <=-L... use pos>=1)
    surv=np.zeros(N)
    d={L:1.0}
    # use array DP over positions 0..L+range; simpler dict->array with offset
    # positions range 1..L+M? survival positions stay <= L+m; use dict for clarity but N small
    dd={L:1.0}
    for t in range(1,N+1):
        nd={}
        for pos,p in dd.items():
            for dlt,pr in ((1,a),(-1,a),(0,om)):
                np_=pos+dlt
                if np_>=1:
                    nd[np_]=nd.get(np_,0.0)+p*pr
        dd=nd
        surv[t-1]=sum(dd.values())
    # Dwass sums: term_m = (L/m) P(S_m=-L) for m=1..M
    term=(L/np.arange(1,M+1))*pSm[1:M+1]
    cdf_m=np.cumsum(term)  # cdf_m[i] = sum_{m=1..i+1} term_m
    total=cdf_m[M-1]
    print(f'annealed Dwass L={L}: total sum_{{m>=1}}(L/m)pSm = {total:.6f} (should ->1)')
    print(' n, DP survival, Dwass sum_{m>n}, ratio:')
    for n in [10,30,50,80,100,120,150]:
        if n>N: continue
        # sum_{m>n} term = total - sum_{m=1..n} = total - cdf_m[n-1]
        dw=total-cdf_m[n-1]
        print(f'  n={n:4d}: DP={surv[n-1]:.6e} Dwass={dw:.6e} ratio={surv[n-1]/dw:.4f}')

if __name__=='__main__':
    # ---- sandwich with D=2, x in {2.5,3,4,6} ----
    N=20000; CH=np.array([5000,10000,20000])
    p,q=53,84; slope=p/q
    xs=[2.5,3.0,4.0,6.0]
    D=2
    shifts=set()
    for x in xs: shifts|={x-D,x,x+D}
    t0=time.time()
    res={xx:surv_slope_run(slope,xx,N,CH) for xx in sorted(shifts)}
    sturm={x:surv_slope_run(RHO,x,N,CH) for x in xs}
    print(f'DP done {time.time()-t0:.0f}s')
    print('\nSandwich P^per(x-D) <= P^sturm(x) <= P^per(x+D), slope=53/84:')
    for x in xs:
        for i,nn in enumerate(CH):
            lo=res[x-D][i]; mid=sturm[x][i]; hi=res[x+D][i]
            ok = lo<=mid+1e-15 and mid<=hi+1e-15
            print(f'  x={x} n={nn}: lo={lo:.6e} mid={mid:.6e} hi={hi:.6e} {"OK" if ok else "FAIL"} gap={hi/lo if lo>0 else float("inf"):.3f}')
    # also check tighter: does P^per(x) alone bracket sturm within factor?
    print('\nP^per(x) vs P^sturm(x) ratio (same x, no shift):')
    # need per at xs too
    perx={x:surv_slope_run(slope,x,N,CH) for x in xs}
    for x in xs:
        for i,nn in enumerate(CH):
            print(f'  x={x} n={nn}: per={perx[x][i]:.6e} sturm={sturm[x][i]:.6e} ratio={perx[x][i]/sturm[x][i]:.4f}')
    print('\n=== Dwass-Takacs annealed ===')
    dwass_check(3,150,30000)
