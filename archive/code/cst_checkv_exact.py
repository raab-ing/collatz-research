"""Exact reversed-walk harmonic ratios via lattice survival recursion.

Reversed walk: step +1 w.p. (1-rho) [lattice (k+1,m)], step -beta w.p. rho
[lattice (k,m+1)], height h(k,m) = k - m*beta. Positivity cone h > 0.
Survival table backward in time; ratios S_T(x)/S_T(1) -> V(x)/V(1).

Needed states: V(1) at (1,0); V(s+1-2alpha) at (s-1,2) since
  s+1-2alpha = (s-1) - 2*(alpha-1) = k - m*beta with k=s-1, m=2.
"""
import numpy as np, math, json, sys
ALPHA=math.log2(3.0);BETA=ALPHA-1;rho=1/ALPHA

def survival_table(T):
    K=2*T+8;M=T+8
    # k index offset: allow negative k down to -T
    koff=T+4
    Kg=np.arange(K)[:,None]-koff   # actual k values
    Mg=np.arange(M)[None,:]        # actual m values
    H=Kg-BETA*Mg                   # height lattice
    pos=H>1e-12
    S=pos.astype(np.float64)       # survive 0 steps = being positive
    for t in range(1,T+1):
        up=np.zeros_like(S)        # S_t(k+1,m): shift in k
        up[:-1,:]=S[1:,:]
        dn=np.zeros_like(S)        # S_t(k,m+1): shift in m
        dn[:,:-1]=S[:,1:]
        S=np.where(pos,(1-rho)*up+rho*dn,0.0)
    return S,koff

def main():
    T=int(sys.argv[1]) if len(sys.argv)>1 else 600
    S,koff=survival_table(T)
    def at(k,m):return S[k+koff,m]
    base=at(1,0)
    print(f'T={T}  S(1)={base:.6e}')
    ratios={}
    mc=json.load(open('data/cst-harmonic-ratios-reversed.json'))
    print(f"{'s':>3} {'x':>8} {'exact_ratio':>11} {'mc_ratio':>9} {'diff%':>7}")
    for s in range(3,16):
        sv=at(s-1,2)
        r=sv/base
        ratios[s]=r
        x=s+1-2*ALPHA
        print(f"{s:>3} {x:>8.4f} {r:>11.4f} {mc[str(s)]:>9.4f} {100*(r-mc[str(s)])/mc[str(s)]:>7.2f}")
    json.dump(ratios,open('data/cst-harmonic-ratios-exact.json','w'))
    print('saved data/cst-harmonic-ratios-exact.json')

if __name__=='__main__':
    main()
