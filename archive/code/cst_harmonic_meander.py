"""Exact harmonic function and h-transformed meander for the two-valued walk.

States are (a,b) = (weight,time) integer pairs; height x = alpha a - b.
Positivity x>0 is exactly 3^a > 2^b. Transitions in height:
  up:   x -> x+beta   (a,b)->(a+1,b+1)  prob rho
  down: x -> x-1      (a,b)->(a,b+1)    prob 1-rho

V(x) is computed by the survival-ratio limit V(x)/V(0) ~ S_T(x)/S_T(0).
"""
import numpy as np, math, json, time
ALPHA=math.log2(3.0);BETA=ALPHA-1;rho=1/ALPHA

def positivity_thresholds(T):
    # amin[b]: minimum weight a with 3^a > 2^b, exact integer check
    amin=np.zeros(T+2,dtype=int)
    for b in range(1,T+2):
        a=int(math.floor(b/ALPHA))+1
        # exact verification/adjustment
        while 3**a <= 2**b: a+=1
        while a>0 and 3**(a-1) > 2**b: a-=1
        amin[b]=a
    return amin

def survival_table(T):
    """S(x) = prob of surviving T steps from height x, as array indexed [a,b].
    Backward recursion over remaining time."""
    amin=positivity_thresholds(T)
    # arrays indexed [a,b], a,b in [0,T+1]
    S=np.ones((T+2,T+2))
    # mask of positive states
    pos=np.zeros((T+2,T+2),dtype=bool)
    for b in range(T+2):
        pos[amin[b]:,b]=True
    pos[0,0]=True  # boundary start
    for rem in range(1,T+1):
        newS=np.zeros_like(S)
        # up transition: (a,b) receives from (a+1,b+1)
        up=np.zeros_like(S);up[:-1,:-1]=S[1:,1:]
        # down transition: from (a,b+1)
        dn=np.zeros_like(S);dn[:,:-1]=S[:,1:]
        # killed if x-1 <= 0 i.e. target (a,b+1) not positive -> zero contribution
        dnpos=np.zeros_like(S)
        valid_dn=np.zeros((T+2,T+2),dtype=bool)
        # down target (a,b+1) positive means a >= amin[b+1]
        for b in range(T+1):
            valid_dn[:,b]=(np.arange(T+2)>=amin[b+1])
        newS=rho*up+(1-rho)*np.where(valid_dn,dn,0.0)
        S=np.where(pos,newS,0.0)
        # states at horizon end beyond table edge irrelevant
    return S,pos,amin

def main(T=800):
    t0=time.time()
    S,pos,amin=survival_table(T)
    # V ratios: V(a,b)/V(0) ~ S(a,b)/S(0,0)
    base=S[0,0]
    print('survival from 0 horizon',T,':','%.6e'%base,' time','%.1f'%(time.time()-t0))
    # extract V ratios along small heights: states at small a,b
    print('sample V ratios (height, V/V0):')
    rows=[]
    for b in range(2,60):
        a=amin[b]
        if S[a,b]>0:
            x=ALPHA*a-b
            rows.append((b,a,x,S[a,b]/base,x+0.5))
    for b,a,x,ratio,lin in rows[:25]:
        print(f'b{b} a{a} x={x:.4f} Vratio={ratio:.4f} ratio-x={ratio-x:.4f}')
    # undershoot constant estimate: V(x)-x at large x
    print()
    print('Vratio - x at larger heights (approaching stationary undershoot mean):')
    for b in [100,200,400,600,700]:
        if b<T:
            a=amin[b]+2
            x=ALPHA*a-b
            print(f'b{b} x={x:.4f} Vratio-x={S[a,b]/base-x:.4f}')
    # save table needed for meander simulation: store S and pos arrays
    np.savez_compressed('data/cst-harmonic-survival.npz',S=S,pos=pos,amin=amin,T=T)
    print('saved npz')

if __name__=='__main__':
    main()
