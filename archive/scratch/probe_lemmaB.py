"""probe_lemmaB.py — numerically probe Lemma B constant growth.

Prediction (Route B):  G_n^{w^{(h)}}/K_n = a_{w^{(h)}}/a_1 + O(h^{-a}/n).
Compare piecewise w^{(h)} to smooth truncated w_t^{(R)}:
   diff(h) = |G^{w^{(h)}}/K - G^{w_t^{(R)}}/K|
         ~ | O(h)  [profile+approx]  +  O(h^{-a}/n)  [ratio.md const]  +  O_smooth(n^-1) |
As h->0 the h^{-a}/n term should eventually dominate and diff(h) GROWS.
A minimum at h* ~ n^{-1/(1+a)} confirms polynomial constant growth ~h^{-a}.

If instead diff(h) -> 0 monotonically as h->0, the constant does NOT blow up
(even better).  If diff(h) blows up like h^{-beta} with beta large, gamma
shrinks.
"""
import math, sys, cmath
import numpy as np
sys.path.insert(0,'.')
from sig_Phi_expansion import phi_of, RHO
from verify_Gtn import Gt, Kn, xL_of, T, LN3
from verify_pathB import build_wh, G_arr

def probe(k,d,s=3,R=10):
    L,w0,xL=xL_of(k,d,s)
    Knv=Kn(L,w0)
    pts0=np.array([0.0])
    # smooth truncated w_t^{(R)}: w_t on [0,R], =1 above
    Gs=G_arr(L,w0,pts0,T,1,float(R))
    print(f"k={k} L={L} xL={xL:.4f} Kn={Knv:.4e}  Gs/K={Gs/Knv:.6f}")
    print(f"  {'h':>8} {'#pts':>6} {'diff/K':>12} {'diff*n':>12} {'diff*h^a*n':>12}")
    for h in [0.0078125,0.00390625,0.001953125,0.0009765625,
              0.00048828125,0.000244140625,0.0001220703125]:
        pts=build_wh(R,h)
        Gh=G_arr(L,w0,pts,T,0,float(R))
        d=abs(Gh-Gs)/Knv
        # if diff ~ C h^{-a}/n  then diff*n*h^{a} ~ const ; try a=0.4
        print(f"  {h:8.5f} {len(pts):6d} {d:12.4e} {d*L:12.4e} {d*L*(h**0.4):12.4e}")

if __name__=='__main__':
    # smallest record first for speed
    for (k,d) in [(485,306)]:
        probe(k,d)
        print()
