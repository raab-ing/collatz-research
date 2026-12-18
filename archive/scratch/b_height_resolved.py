"""Height-resolved twist contribution at selected bridge times.

For chosen (n,w0,t): compute bridge marginal over w_t, then
E[2^{-H_t} 1_{up at t} | w_t=w] summed -> contribution by height bin.
Also P_bridge(w_t=w) profile to see where mass sits.
"""
import numpy as np, math, sys
sys.path.insert(0,'scratch')
from b_profile import minw_arr

ALPHA=math.log2(3.0); rho=1.0/ALPHA; LN2=math.log(2.0)

def fw_bw(n, wn):
    mw=minw_arr(n); W=wn+2; ar=np.arange(W)
    fw=np.zeros((n+1,W)); fw[0,0]=1.0
    for t in range(1,n+1):
        prev=fw[t-1]; cur=fw[t]
        zmask=ar>=mw[t]
        cur+=np.where(zmask,prev*(1-rho),0.0)
        sh=np.zeros(W);sh[1:]=prev[:-1]*rho
        cur+=np.where(zmask,sh,0.0)
        # normalize row to avoid underflow: keep running scale via max
        mx=cur.max()
        if mx>0: cur/=mx
        fw[t]=cur
    # NOTE: row normalization breaks absolute probs; instead recompute with log scale.
    return None

def profile(n, wn, tstar):
    """Return arrays over w: fwN[t*][w], bwN[t*+1][w+1] with log scales,
    then bridge marginal m[w] propto fw*bw and twist contrib."""
    mw=minw_arr(n); W=wn+2; ar=np.arange(W)
    # forward normalized + logM
    fw=np.zeros((n+1,W)); fw[0,0]=1.0; logM=np.zeros(n+1)
    for t in range(1,n+1):
        prev=fw[t-1]; cur=fw[t]
        zmask=ar>=mw[t]
        cur+=np.where(zmask,prev*(1-rho),0.0)
        sh=np.zeros(W);sh[1:]=prev[:-1]*rho
        cur+=np.where(zmask,sh,0.0)
        mx=cur.max()
        if mx>0: cur/=mx; logM[t]=logM[t-1]+math.log(mx)
        else: logM[t]=logM[t-1]
    bw=np.zeros((n+1,W)); bw[n,wn]=1.0; logN=np.zeros(n+1)
    for t in range(n-1,-1,-1):
        nxt=bw[t+1]; cur=bw[t]
        zmask=(ar>=mw[t+1])
        cur+=np.where(zmask,nxt*(1-rho),0.0)
        sh=np.zeros(W);sh[:-1]=nxt[1:]
        zmask2=(ar+1>=mw[t+1])&(ar+1<W)
        cur+=np.where(zmask2,sh*rho,0.0)
        cur*=(ar>=mw[t])
        mx=cur.max()
        if mx>0: cur/=mx; logN[t]=logN[t+1]+math.log(mx)
        else: logN[t]=logN[t+1]
    # joint mass at time t*: J[w] = fw_raw[t*][w]*bw_raw[t*][w] -> bridge marginal of w_{t*}
    # but for twist we need up-step t*->t*+1: mass = fw[t*][w]*rho*bw[t*+1][w+1]*inc
    t=tstar
    back=np.zeros(W); back[:-1]=bw[t+1,1:]
    mass=fw[t]*rho*back  # proportional (missing exp scales which cancel in ratios)
    # normalize mass to sum 1 for marginal; but scales: fw has exp(logM[t]), bw exp(logN[t+1])
    # both constant across w -> ratios fine
    mass=mass/mass.sum()
    H=ALPHA*ar-t
    inc=np.exp(-np.maximum(H,0)*LN2)
    contrib=mass*inc
    V=ar-t*rho  # V_t = w - t rho ; H=alpha*V
    # bin by V
    edges=[0,0.5,1,2,3,5,8,12,20,40,80,200]
    print(f'n={n} w0={wn} t={t}: total twist contrib c[t]={contrib.sum():.4e}')
    print('  V-bin : P(up at t, V in bin) : twist contrib')
    for i in range(len(edges)-1):
        m=(V>=edges[i])&(V<edges[i+1])
        pm=mass[m].sum(); pc=contrib[m].sum()
        if pm>1e-9 or pc>1e-12:
            print(f'  [{edges[i]:5.1f},{edges[i+1]:5.1f}): P={pm:.3e} contrib={pc:.3e}')
    # also marginal of V_t regardless of up
    # P_bridge(w_t=w) propto fw[t][w]*bw[t][w]
    jt=fw[t]*bw[t]; jt=jt/jt.sum()
    print('  marginal P(V_t in bin) [any step]:')
    for i in range(len(edges)-1):
        m=(V>=edges[i])&(V<edges[i+1])
        pm=jt[m].sum()
        if pm>1e-6: print(f'    [{edges[i]:5.1f},{edges[i+1]:5.1f}): {pm:.3e}')

if __name__=='__main__':
    n=int(sys.argv[1]); wn=int(sys.argv[2]); ts=[int(x) for x in sys.argv[3:]] or [n//2]
    for t in ts: profile(n,wn,t)
