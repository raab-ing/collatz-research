"""Compute invariant section near x~1 via BACKWARD iteration of inverse affine maps.
T_v^{-1}(w) = [1 - w(1-x) r_v] / x^{g_v}   (affine in w, slope -(1-x)r_v/x^{g_v}).
Section at time v: Gsec_v = lim_{N->inf} T_v^{-1} o T_{v+1}^{-1} o ... o T_{v+N-1}^{-1}(w0)
= iterate w <- T_j^{-1}(w) for j=v+N-1 down to v  (apply innermost first? careful with order).
Composition: Gsec = T_v^{-1}( T_{v+1}^{-1}( ... T_{v+N-1}^{-1}(w0))).
So start w=w0 at 'time v+N', apply T_{v+N-1}^{-1} first? No:
Gsec_v = T_v^{-1} o T_{v+1}^{-1} o ... o T_{v+N-1}^{-1} (w0)
means: w1 = T_{v+N-1}^{-1}(w0); w2=T_{v+N-2}^{-1}(w1); ... ; wN=T_v^{-1}(w_{N-1}).
So iterate j from v+N-1 DOWN to v applying T_j^{-1}.
"""
import numpy as np, math
from mobius_affine import load_sequences
from pdet_dp import ALPHA
m=400000
g,r,muarr=load_sequences(m)

def section_at(x, v, N=400, w0=0.5):
    """section value Gsec at time v (phase phi_v) for point x, via N backward steps."""
    w=complex(w0)
    omx=1-x
    for j in range(v+N-1, v-1, -1):
        # T_j^{-1}(w) = [1 - w*(1-x)*r_j]/x^{g_j}
        gj=g[j-1]; rj=r[j-1]   # careful: index j -> step j uses g[j-1],r[j-1] (g_1..g_{m-1})
        xgj = x**gj
        w=(1.0 - w*omx*rj)/xgj
    return w

# test at several v, x=0.9,0.95 ; compare two different w0 (convergence check) and vs DP
xs=[0.9,0.95]
for x in xs:
    for v in [100000, 200000, 300000, 399000]:
        s1=section_at(x,v,N=500,w0=0.5)
        s2=section_at(x,v,N=500,w0=1.7)
        print(f'x={x} v={v}: sec(w0=.5)={s1:.6f} sec(w0=1.7)={s2:.6f} |diff|={abs(s1-s2):.2e}')
