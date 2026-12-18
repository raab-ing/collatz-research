"""Monte Carlo verification of Part B renewal framework (fixed tail sampler).

Ladder epochs (tau_i,H_i) iid with joint law:
  - tau<=TDP=20000: joint hist from lad_joint.npz (NOT normalized; mass=tot)
  - tau>TDP: P(tau>t)=q_t ~ C_TAU t^{-1/2}; conditional P(tau>TDP+s|tau>TDP)
    = (TDP/(TDP+s))^0.5  =>  tau = TDP / V^2, V~Unif(0,1)
  - H for tail epochs ~ marginal_h hist (approx; conditional H|large T ~0.25)

Checks for grid of x,n:
  (a) u_n(x)=P(T_{M(x)}>n)  vs exact survival DP values
  (b) lower bound u_n >= q_n * E[min(M,N+1)]
  (c) upper bound u_n <= P(T_{B(x)}>n)+P(M(x)>B(x))
"""
import math, numpy as np, sys, time

TDP=20000
tbin=10; hdx=0.005
C_TAU=0.6674   # q_t ~ C_TAU t^{-1/2}

z=np.load('scratch/lad_joint.npz')
joint=z['joint']                    # [2002,202], mass tot<1
tot=float(joint.sum())
P_TAIL=1.0-tot
print(f'joint mass={tot:.6f}  P(tau>{TDP})={P_TAIL:.6f}  q_TDP~{C_TAU/math.sqrt(TDP):.6f}')

tt=(np.arange(joint.shape[0])+0.5)*tbin
hh=(np.arange(joint.shape[1])+0.5)*hdx
TT,HH=np.meshgrid(tt,hh,indexing='ij')
probs=joint.ravel()                  # sums to tot (NOT 1)
cdf=np.cumsum(probs)                 # cdf[-1]=tot
# h marginal for tail epochs
mh=z['marg_h']; mh_cdf=np.cumsum(mh)/mh.sum()
h_cent=(np.arange(len(mh))+0.5)*hdx

def draw_pairs(rng,count):
    u=rng.random(count)
    tau=np.empty(count); h=np.empty(count)
    inb=u<cdf[-1]
    idx=np.searchsorted(cdf,u[inb],side='right')
    idx=np.clip(idx,0,len(cdf)-1)
    tau[inb]=TT.ravel()[idx]; h[inb]=HH.ravel()[idx]
    nt=int((~inb).sum())
    if nt:
        V=rng.random(nt)
        tau[~inb]=TDP/(V*V)          # >TDP, heavy tail index 1/2
        uh=rng.random(nt)
        h[~inb]=np.interp(uh,mh_cdf,h_cent)
    return tau,h

def simulate(x,n,nsamp,rng):
    surv=np.zeros(nsamp); Emin=np.zeros(nsamp); TB=np.zeros(nsamp)
    B=max(3,int(math.ceil(2.477*x+8*math.sqrt(max(x,0.25))+3)))
    for i in range(nsamp):
        T=0.0;D=0.0;k=0;M=None;Nn=0
        while True:
            tau,h=draw_pairs(rng,64)
            for tv,hv in zip(tau,h):
                T+=tv;D+=hv;k+=1
                if T<=n: Nn=k
                if D>=x and M is None:
                    M=k
                    surv[i]=1.0 if T>n else 0.0
                    Emin[i]=min(M,Nn+1); break
                if T>n and M is None:
                    surv[i]=1.0
                    Emin[i]=min(k,Nn+1); break
            else:
                continue
            break
        tb,_=draw_pairs(rng,B); TB[i]=tb.sum()
    return surv.mean(),Emin.mean(),(TB>n).mean(),B

if __name__=='__main__':
    rng=np.random.default_rng(12345)
    nsamp=int(sys.argv[1]) if len(sys.argv)>1 else 20000
    z2=np.load('scratch/surv_ratio_check.npz')
    XS2,CH2,res2,q2,Vx2=z2['XS'],z2['CH'],z2['res'],z2['q'],z2['Vx']
    n=int(CH2[-1])
    print(f'n={n}, nsamp={nsamp}')
    Vd=np.load('scratch/V_desc_grid.npz'); xsg,Ug=Vd['xs'],Vd['U']
    print('x    u_MC    u_exact  q_n*U    E[min]   P(T_B>n)  B   u/(qU) lb ub')
    for x in [0.5,1.0,2.0,3.0,5.0,8.0,12.0]:
        u_mc,emin,ptb,B=simulate(x,n,nsamp,rng)
        i=int(np.argmin(np.abs(XS2-x)))
        u_ex=res2[i,-1]; qn=q2[n]; U=float(np.interp(x,xsg,Ug))
        print(f'{x:4.1f} {u_mc:.5f} {u_ex:.5f} {qn*U:.5f} {emin:7.2f} {ptb:.5f} {B:3d}  '
              f'{u_mc/(qn*U):.3f} {qn*emin/(qn*U):.3f} {ptb/(qn*U):.2f}',flush=True)
