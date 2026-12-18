"""Track the full resonance assembly across strict layers.

Assembly: G/F ~ sum_{s>=3} (s-1) R(s) Psi(s) Phi_{k,s}
with R(s) = rho^2 (1-rho)^{s-2} V^(s+1-2alpha)/V^(1),
Psi exact dyadic-carry form, Phi from scan csv.
"""
import numpy as np, math, csv, cmath, json
ALPHA=math.log2(3.0);BETA=ALPHA-1;rho=1/ALPHA

def reversed_harmonic_ratios(T=400):
    # reversed walk: +1 w.p. (1-rho), -beta w.p. rho, zero mean.
    # lattice coords (a,b): bit1 -> (a+1,b+1) height change +beta?? careful:
    # use same (weight,time) coords as forward but reversed heights:
    # reversed height x = -(alpha a - b) + c shifts; simpler: track height
    # x'(a,b) = b - alpha a (mirror of forward). steps: (1,1) prob rho
    # (backward bit1 = forward one), (0,1) prob 1-rho.
    # positive cone x'>0 <=> alpha a - b < 0 <=> BELOW critical line.
    N=2*T+4
    pos=np.zeros((N,N),dtype=bool)
    A=np.arange(N)[:,None];B=np.arange(N)[None,:]
    xp=B-ALPHA*A  # reversed height relative
    pos=(xp>1e-11)
    pos[0,0]=False  # reversed walk can't start at 0 in this mirror; heights shift
    S=np.ones((N,N))
    for rem in range(1,T+1):
        up=np.zeros_like(S);up[:-1,:-1]=S[1:,1:]
        dn=np.zeros_like(S);dn[:,:-1]=S[:,1:]
        S=np.where(pos,rho*up+(1-rho)*dn,0.0)
    return S,xp

def psi_exact(s):
    modulus=2**(s+1)
    inv27=pow(27,-1,modulus)
    total=0j
    for g2 in range(1,s):
        numerator=2**s+3*2**g2+9
        residue=(numerator*inv27)%modulus
        total+=cmath.exp(-2j*math.pi*residue/modulus)
    return total/(s-1)

def harmonic_ratio_values():
    # compute V-check ratios by direct survival recursion for the reversed walk
    # at heights x = s+1-2alpha for s>=3, normalized at x=1.
    # Heights are lattice values alpha*m - n form: s+1-2alpha = (s+1) - 2alpha.
    # In mirror coords x' = b - alpha a: need states with b-alpha a = s+1-2alpha hmm
    # x'(a,b) = b - alpha a; target positive small heights. lattice states:
    # (a,b) = (2, s+1): x' = s+1 - 2alpha YES exact.
    T=400
    S,xp=reversed_harmonic_ratios(T)
    def surv_at(xa,xb):
        return S[xa,xb]
    # normalization state for x'=1: b - alpha a = 1 -> (a,b)=(1,2): 2-alpha=0.415 no
    # need exact lattice reps: x'=1 = b - alpha a -> b = alpha a + 1 non-integer...
    # heights s+1-2alpha ARE on lattice at (a,b)=(2,s+1). x'=1 not on this coset.
    # Use ratio consistency instead: harmonic function values needed at lattice
    # heights of the SAME coset. V(1) in the formula refers to height 1 which IS
    # on lattice: 1 = alpha*1 - (alpha-1)?? not integer. Hmm: lattice heights are
    # alpha a - b; 1 = alpha a - b -> solutions? a,b integers: alpha a - b = 1
    # approximated never exact (irrational). The formula's V(1) is the harmonic
    # function evaluated at real point 1 (walk starts can be any real). So compute
    # survival from arbitrary real start heights directly in height space.
    return None

def reversed_survival_heightspace(x0,Tsteps=3000,paths=40000,seed=7):
    # Monte Carlo survival estimate for reversed walk from height x0:
    # steps +1 w.p. (1-rho), -beta w.p. rho; survival = never below 0.
    rng=np.random.default_rng(seed)
    surv=0
    for i in range(paths):
        x=x0;ok=True
        for t in range(Tsteps):
            x+=1.0 if rng.random()<1-rho else -BETA
            if x<0:ok=False;break
        surv+=ok
    return surv/paths

if __name__=='__main__':
    print('computing harmonic ratios by Monte Carlo (ratios independent of sqrtT decay)')
    print('NOTE: survival decays as 1/sqrtT; ratio estimation needs care — use fixed T.')
    xs={s:s+1-2*ALPHA for s in range(3,16)}
    xs[1]=1.0
    # survival ratio V(x)/V(1) = surv(x)/surv(1) at same T asymptotically exact
    T=1500
    base=reversed_survival_heightspace(1.0,T,30000)
    print('base survival',base)
    ratios={}
    for s in range(3,16):
        sv=reversed_survival_heightspace(xs[s],T,30000)
        ratios[s]=sv/base if base>0 else float('nan')
        print(f's={s} x={xs[s]:.4f} surv={sv:.5f} ratio={ratios[s]:.3f}')
    json.dump(ratios,open('data/cst-harmonic-ratios-reversed.json','w'))
