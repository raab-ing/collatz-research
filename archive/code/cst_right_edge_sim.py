"""Right-edge memory law via the backward (time-reversed) positive meander.

Backward process: starts at endpoint height y = alpha*dy - ky (exact lattice).
Backward bit1 (prob rho): lattice (a+1,b+1), backward height change -beta.
Backward bit0 (prob 1-rho): lattice (a,b+1), height change +1.
Backward height: x'(a,b) = y - alpha a + b. Positivity x' > 0.
Memory increment on backward bit1 steps: 2^{-x'_after} (forward height before the up-step).
"""
import numpy as np, math, time
ALPHA=math.log2(3.0);BETA=ALPHA-1;rho=1/ALPHA

def compute_survival(dy,ky,T=700):
    t0=time.time()
    N=2*T+4
    y=ALPHA*dy-ky
    pos=np.zeros((N,N),dtype=bool)
    # x'(a,b) = y - alpha a + b > 0  <=>  alpha a - b < y
    A=np.arange(N)[:,None];B=np.arange(N)[None,:]
    xprime=y-ALPHA*A+B
    pos=xprime>1e-11
    pos[0,0]=True
    S=np.ones((N,N))
    for rem in range(1,T+1):
        up=np.zeros_like(S);up[:-1,:-1]=S[1:,1:]
        dn=np.zeros_like(S);dn[:,:-1]=S[:,1:]
        newS=rho*up+(1-rho)*dn
        S=np.where(pos,newS,0.0)
    print('survival build time','%.1f'%(time.time()-t0),'S00','%.4e'%S[0,0])
    return S,pos,y

def simulate(dy,ky,nsim=20000,tmax=600,seed=2):
    S,pos,y=compute_survival(dy,ky)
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
            pu=rho*up/sa       # backward bit1 (down-step in backward height)
            pd=(1-rho)*dn/sa   # backward bit0
            tot=pu+pd
            if tot<=0:break
            if rng.random()<pu/tot:
                # backward bit1: memory uses backward height AFTER the step
                xp=y-ALPHA*(a+1)+bb
                mem+=2.0**(-xp)
                a,b=a+1,bb
            else:
                b=bb
        mems[i]=mem
    print('right-edge sim time','%.1f'%(time.time()-t0))
    print('right memory mean %.4f var %.4f'%(mems.mean(),mems.var()))
    print('quantiles',np.round(np.quantile(mems,[.1,.25,.5,.75,.9,.95,.99]),3))
    for j in [1,2,3,4]:
        th=1.0/3**j
        z=np.exp(-2j*np.pi*mems*th).mean()
        print(f'theta=1/{3**j}: |phiR|={abs(z):.5f} arg/pi={np.angle(z)/np.pi:.4f}')
    np.save('data/cst-right-edge-memory-samples.npy',mems)
    return mems

if __name__=='__main__':
    # s=3 parent endpoint: lattice (2964,4697)
    simulate(2964,4697)
