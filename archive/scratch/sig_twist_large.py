"""sig_twist_large.py — twisted sigma-chain DP (numba) on larger records;
verify D/C = Phi vs scan; measure visits to small sigma (local time).
"""
import math, cmath, csv
import numpy as np
from numba import njit

RHO=math.log(2)/math.log(3); ALPHA=1.0/RHO; THETA=2*math.pi/27

@njit(cache=True)
def E_list(k,d,L,m):
    E=np.zeros(m+1,dtype=np.int64)
    for v in range(1,m+1):
        num=k*(v-1); Dv=(num+d-1)//d
        if v==1: Dv=max(Dv,1)
        E[v]=min(Dv,L)
    return E

@njit(cache=True)
def sigma_twist(k,d,L,m,H):
    """DP over sigma in [0,H]; returns (C complex? no: C real, D complex).
    Carries f_re,f_im (twisted mass) and f_count (untwisted).
    Vertex weight a_v(sigma) applied at state sigma at step v (1..m).
    a_v(sigma)=exp(-i*theta*3^{-V}), V=(v-1)-(E_v-sigma-1)*rho, E_v=E[v].
    """
    E=E_list(k,d,L,m)
    # arrays size H+1
    cr=np.zeros(H+1); ci=np.zeros(H+1); cc=np.zeros(H+1)
    cc[0]=1.0; cr[0]=1.0; ci[0]=0.0
    # apply v=1 weight sigma=0
    Ev=E[1]; u=Ev-0; V=(1-1)-(u-1)*RHO
    ang=-THETA*(3.0**(-V)); fr=math.cos(ang); fi=math.sin(ang)
    # mass at sigma=0 = 1*(fr+i fi)
    cr[0]=fr; ci[0]=fi
    for v in range(1,m):
        gv=E[v+1]-E[v]   # g_v = E_{v+1}-E_v
        # suffix sums over sigma of (cc, cr, ci); arr index = sigma (0..H)
        N=H+gv+3
        scr=np.zeros(N); sci=np.zeros(N); scc=np.zeros(N)
        for s in range(H+1):
            scr[s]=cr[s]; sci[s]=ci[s]; scc[s]=cc[s]
        # suffix sums: suff[i]=sum_{j>=i} arr[j]; do from top
        for i in range(N-2,-1,-1):
            scr[i]+=scr[i+1]; sci[i]+=sci[i+1]; scc[i]+=scc[i+1]
        ncr=np.zeros(H+1); nci=np.zeros(H+1); ncc=np.zeros(H+1)
        # sp in 0..min(H, H+gv-1); lo=max(0,sp-gv+1)
        hi=min(H, H+gv-1)
        # weight for target state sp at step v+1
        Ev1=E[v+1]
        for sp in range(0,hi+1):
            lo=sp-gv+1
            if lo<0: lo=0
            ncc[sp]=scc[lo]
            ncr[sp]=scr[lo]; nci[sp]=sci[lo]
            # vertex weight a_{v+1}(sp): V=(v+1-1)-(E_{v+1}-sp-1)rho = v-(E_{v+1}-sp-1)rho
            V=(v+1-1)-(Ev1-sp-1)*RHO
            ang=-THETA*(3.0**(-V)); fr=math.cos(ang); fi=math.sin(ang)
            # multiply (ncr+i nci) by (fr+i fi)
            rr=ncr[sp]*fr - nci[sp]*fi
            ii=ncr[sp]*fi + nci[sp]*fr
            ncr[sp]=rr; nci[sp]=ii
        cr=ncr; ci=nci; cc=ncc
    C=cc.sum()
    Dr=cr.sum(); Di=ci.sum()
    return C,Dr,Di

def V_asc(x):
    v=np.load('scratch/V_renewal_grid.npy'); return float(np.interp(x,v[0],v[1]))

# load scan for Phi
rows=list(csv.DictReader(open('data/cst-memory-family-scan-ext2.csv')))
scan={}
for r in rows:
    try:
        k=int(r['length']); s=int(r['gap_sum'])
        phi=complex(float(r['char_real']),float(r['char_imag']))
        scan[(k,s)]=phi
    except: pass

for (k,d,s) in [(149,94,3),(233,147,3),(317,200,3),(401,253,3),(485,306,3),(5751,3626,3)]:
    L=k-1-s; w0=d-2; m=w0
    H=int(3*math.sqrt(m))+5
    C,Dr,Di=sigma_twist(k,d,L,m,H)
    D=complex(Dr,Di)
    phi=D/C
    phiscan=scan.get((k,s))
    print(f"({k},{d}) s={s} m={m} H={H}: C={C:.4e} Phi={phi:.6f} scan={phiscan} diff={abs(phi-phiscan) if phiscan else 'NA'}")
