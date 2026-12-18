"""Simulate the exact h-transformed positive meander using survival-ratio harmonic table.

Transitions from state (a,b): up (a+1,b+1) prob rho*S[a+1,b+1]/S[a,b],
down (a,b+1) prob (1-rho)*S[a,b+1]/S[a,b]. Memory increment 2^{-(alpha a - b)} on up-steps.
"""
import numpy as np, math, time
ALPHA=math.log2(3.0);rho=1/ALPHA

def main(nsim=20000,tmax=600,seed=1):
    d=np.load('data/cst-harmonic-survival.npz')
    S,pos,amin=d['S'],d['pos'],d['amin']
    rng=np.random.default_rng(seed)
    t0=time.time()
    mems=np.zeros(nsim)
    Na,Nb=S.shape
    for i in range(nsim):
        a,b=0,0
        mem=0.0
        for t in range(tmax):
            bb=b+1
            sa=S[a,b]
            if sa<=0:break
            up=S[a+1,bb] if a+1<Na else 0.0
            dn=S[a,bb]
            pu=rho*up/sa
            pd=(1-rho)*dn/sa
            tot=pu+pd
            if tot<=0:break
            if rng.random()<pu/tot:
                mem+=2.0**(-(ALPHA*a-b))
                a,b=a+1,bb
            else:
                b=bb
        mems[i]=mem
    print('simulated',nsim,'time','%.1f'%(time.time()-t0))
    print('edge memory mean %.4f var %.4f'%(mems.mean(),mems.var()))
    print('quantiles',np.round(np.quantile(mems,[.1,.25,.5,.75,.9,.95,.99]),3))
    for j in [1,2,3,4]:
        th=1.0/3**j
        z=np.exp(-2j*np.pi*mems*th).mean()
        print(f'theta=1/{3**j}: |phi|={abs(z):.5f} arg/pi={np.angle(z)/np.pi:.4f}')
    np.save('data/cst-meander-memory-samples.npy',mems)

if __name__=='__main__':
    main()
