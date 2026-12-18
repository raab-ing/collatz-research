"""Check the ratio u_n(x)/q_n -> V_desc(x), i.e. P_x(tau>n) = V_desc(x)*q_n*(1+o(1)).

u_n(x)=P_x(tau>n) via numba DP grid; q_n=P_0(tau>n) via killed DP;
V_desc(x) from scratch/V_desc_grid.npz.
"""
import math, numpy as np, sys, time
sys.path.insert(0,'.')
from survival_numba import surv_all

ALPHA=math.log2(3.0); rho=1.0/ALPHA

def killed_q(N):
    q=np.empty(N+1); q[0]=1.0
    dist=np.array([1.0])
    for t in range(1,N+1):
        nd=np.empty(t+1)
        nd[0]=(1-rho)*dist[0]
        nd[1:t]=rho*dist[0:t-1]+(1-rho)*dist[1:t]
        nd[t]=rho*dist[t-1]
        b=int(math.floor(t*rho))+1
        if b>0: nd[:b]=0.0
        dist=nd; q[t]=dist.sum()
    return q

if __name__=='__main__':
    N=int(sys.argv[1]) if len(sys.argv)>1 else 60000
    XS=np.array([0.25,0.5,0.75,1.0,1.5,2.0,2.5,3.0,4.0,5.0,6.0,8.0,10.0,12.0,15.0,18.0])
    CH=np.array([2000,5000,10000,20000,40000,60000]); CH=CH[CH<=N]
    t0=time.time()
    q=killed_q(N)
    print('q done',round(time.time()-t0,1),'s; q_n*sqrt(n) tail:',[round(q[n]*math.sqrt(n),4) for n in CH])
    res=surv_all(XS,N,CH)
    print('surv done',round(time.time()-t0,1),'s')
    Vd=np.load('scratch/V_desc_grid.npz'); xs_g,U_g=Vd['xs'],Vd['U']
    Vx=np.interp(XS,xs_g,U_g)
    print('\nx      V_desc   |  u_n/q_n at checkpoints (should -> V_desc)')
    hdr='        '+' '.join(f'n={c:<7d}' for c in CH)
    print(hdr)
    for i,x in enumerate(XS):
        row=[]
        for j,n in enumerate(CH):
            u=res[i,j]
            row.append(u/q[n] if q[n]>0 else np.nan)
        print(f'{x:5.2f} {Vx[i]:7.3f} | '+' '.join(f'{v:9.4f}' for v in row))
    np.savez('scratch/surv_ratio_check.npz',XS=XS,CH=CH,res=res,q=q,Vx=Vx)
