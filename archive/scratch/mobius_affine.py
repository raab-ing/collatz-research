"""Affine cocycle iteration for G_v(x) using actual (g_v, r_v=g_v+mu_v) sequences.
G_{v+1}(x) = alpha_v(x) G_v(x) + beta_v(x),
alpha_v = -x^{g_v}/((1-x) r_v),  beta_v = 1/((1-x) r_v).
Exact (same recursion as normalized pgf). Cheap: O(m*nx).
"""
import numpy as np, math
from pdet_dp import compute_g, ALPHA

def load_sequences(m):
    """return g[0..m-2]=g_1..g_{m-1}, r[0..m-2]=r_1..r_{m-1} (r_v=g_v+mu_v)."""
    k=int(round(m*ALPHA))+4; L=k-1-3
    g=compute_g(m,L).astype(np.float64)
    muarr=np.load('mu_sturm_400000_3.npy')
    # muarr[v] ~ mu at step v; need r_v = g_v + mu_v for v=1..m-1
    # g[v-1]=g_v ; mu_v = muarr[v] (verify indexing: muarr[0]=0=mu_1? check)
    mu=muarr[:m]  # muarr[0..m-1]
    r=g+mu[1:m]   # r_v = g_v + mu_v, v=1..m-1 -> index v-1: g[v-1]+mu[v]
    # careful: g has length m-1 (g_1..g_{m-1}); mu[1:m] length m-1 -> mu_2..mu_m?
    return g, r, muarr

if __name__=='__main__':
    m=400000
    g,r,muarr=load_sequences(m)
    print('len g',len(g),'len r',len(r),'r[:5]',r[:5],'r[-3:]',r[-3:])
    # verify against DP checkpoint G values (mobius_run1.npz) at x=0.5, v~198000
    d=np.load('mobius_run1.npz'); xs=d['xs']; G=d['G']; VV=d['VV']
    x=0.5; j=list(xs).index(x)
    # iterate affine from v=1 to m, record at VV
    Gv=np.ones(len(xs),dtype=complex)  # will do scalar x for now
    # do scalar x=0.5
    gv=Gv  # placeholder
    # scalar iteration
    Gx=1.0+0j
    target=set(int(v) for v in VV)
    out={}
    omx=1-x
    for v in range(1,m):
        gv_=g[v-1]; rv=r[v-1]
        alpha=- (x**gv_)/(omx*rv); beta=1.0/(omx*rv)
        Gx=alpha*Gx+beta
        if (v+1) in target: out[v+1]=Gx
    # compare
    for i,v in enumerate(VV):
        v=int(v)
        if v in out:
            print(f'v={v}: affine={out[v]:.10f} DP={G[i,j]:.10f} diff={abs(out[v]-G[i,j]):.2e}')
