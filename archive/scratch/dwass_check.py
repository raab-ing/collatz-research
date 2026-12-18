"""Dwass-Takacs ballot identity check on annealed (exchangeable) skeleton."""
import math, numpy as np

RHO=1.0/math.log2(3.0)

def dwass_check(L=3, N=150, M=40000):
    a=RHO*(1-RHO); om=1-2*a
    W=2*M+3
    dist=np.zeros(W); dist[M]=1.0
    pSm=np.zeros(M+1)
    for m in range(1,M+1):
        nd=np.zeros(W)
        nd[1:W-1]=a*dist[0:W-2]+om*dist[1:W-1]+a*dist[2:W]
        dist=nd
        pSm[m]=dist[M-L]
    # survival DP start at L kill <1
    surv=np.zeros(N)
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
    term=(L/np.arange(1,M+1))*pSm[1:M+1]
    cdf_m=np.cumsum(term); total=cdf_m[M-1]
    print(f'annealed Dwass L={L}: sum_{{m>=1}}(L/m)pSm(M={M}) = {total:.6f} (->1 expected)')
    # tail estimate: term_m ~ (L/m)*c m^{-1/2} = cL m^{-3/2}; tail ~2cL M^{-1/2}
    print(' n, DP, Dwass sum_{m>n}, ratio:')
    for n in [10,30,50,80,100,120,150]:
        dw=total-cdf_m[n-1]
        print(f'  n={n:4d}: DP={surv[n-1]:.6e} Dwass={dw:.6e} ratio={surv[n-1]/dw:.4f}')

if __name__=='__main__':
    dwass_check(3,150,40000)
    dwass_check(1,150,40000)
