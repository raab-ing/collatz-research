"""verify_pathB.py — test the Path-B approximation mechanism.

ratio.md G_n uses ARRIVAL weights prod_{i=1}^n w(Z_i); our G_{t,n} uses
DEPARTURE weights prod_{j=0}^{n-1} w_t(Z_j), w_t(z)=exp(-i t 3^{-z}), t=pi/18.
They relate by  G_{t,n} = exp(-it(f(x)-f(y))) * G_n^{w_t}  (endpoint phase).

Path B: approximate smooth w_t on strip [0,R] by piecewise-constant w^{(h)}
with breakpoints at Z+rho*Z points.  Check:
   G_n^{w^{(h)}}/K_n  ~=  exp(+it(f(x)-f(y))) * G_{t,n}/K_n   (as h->0, n large)

Walk: increments +a=+(1-rho) prob rho / -b=-rho prob 1-rho.
Position Z_j = u - j*rho (u=#up).  Survival Z_j>0.
Arrival weight w^{(h)}(Z_j) applied when arriving at time j=1..n.
"""
import math, sys, cmath
import numpy as np
from numba import njit

sys.path.insert(0,'.')
from sig_Phi_expansion import phi_of, RHO
from verify_Gtn import Gt, Kn, xL_of, T, LN3

# ---- piecewise-constant w^{(h)} on [0,R], =1 above R ----
# breakpoints: orbit points a+b*rho in [0,R] chosen ~uniform mesh h.
# w^{(h)}(z) = w_t(z_k) on [z_k, z_{k+1});  w_t(z)=exp(-i t 3^{-z}).

def build_wh(R, h, t=T):
    """Breakpoints = orbit points a+b*rho in [0,R] with |b|<=J ~ 1/(2h),
    greedily thinned to min spacing h/2.  Returns sorted float array.
    w^{(h)}(z)=w_t(largest bkpt <= z);  =1 for z>=R."""
    J=int(math.ceil(1.0/(2*h)))+2
    pts=set()
    for b in range(-J,J+1):
        # z = a + b*rho in [0,R]  =>  a in [-b*rho, R - b*rho]
        lo=math.ceil(-b*RHO - 1e-12)
        hi=math.floor(R - b*RHO + 1e-12)
        for a in range(lo,hi+1):
            z=a+b*RHO
            if -1e-9 <= z <= R+1e-9:
                pts.add(round(z,12))
    pts=sorted(pts)
    # greedy thin: keep point if >= h/2 past last kept
    keep=[]; last=-1e9
    for z in pts:
        if z-last>=h/2:
            keep.append(z); last=z
    # ensure coverage near R: append R itself is NOT orbit generally; rely on =1 above pts[-1]
    return np.array(keep)

def wval_of(z, pts, t=T):
    """piecewise-constant approx of w_t: value = w_t at largest bkpt <= z;
    for z>=R (max pt) -> 1 ; for z<min pt -> w_t(min pt)."""
    # binary search
    if z>=pts[-1]:
        return 1.0+0j   # above strip -> 1
    # find interval
    idx=np.searchsorted(pts,z,side='right')-1
    if idx<0:
        zk=pts[0]
    else:
        zk=pts[idx]
    return cmath.exp(-1j*t*math.exp(-LN3*zk))

@njit(cache=True)
def G_arr(n, w0, pts, t, smooth, Rcap):
    """arrival-weighted kernel prod_{i=1}^n w(Z_i); returns complex.
    pts = sorted breakpoint array (float); w=1 above pts[-1].
    smooth!=0 -> use exact w_t(z)=exp(-i t 3^{-z}) (ignore pts), unless znew>Rcap -> w=1."""
    rho=RHO
    dp_r=np.zeros(n+2); dp_i=np.zeros(n+2)
    dp_r[0]=1.0
    for j in range(0,n):
        nd_r=np.zeros(n+2); nd_i=np.zeros(n+2)
        jrho=j*rho
        if j==0:
            umin=0; umax=0
        else:
            umin=int(math.floor(jrho))+1
            if umin<0: umin=0
            umax=j
        for u in range(umin,umax+1):
            zr=dp_r[u]; zi=dp_i[u]
            if zr==0.0 and zi==0.0: continue
            for du,pr in ((1,rho),(0,1-rho)):
                un=u+du
                znew=un-(j+1)*rho
                if znew<=0: continue
                w=1.0+0j
                if smooth!=0:
                    if znew<=Rcap:
                        ang=-t*math.exp(-LN3*znew)
                        w=complex(math.cos(ang),math.sin(ang))
                elif znew<pts[-1]:
                    idx=int(np.searchsorted(pts,znew,side='right'))-1
                    if idx<0: idx=0
                    zk=pts[idx]
                    ang=-t*math.exp(-LN3*zk)
                    w=complex(math.cos(ang),math.sin(ang))
                wr=zr*pr; wi=zi*pr
                nd_r[un]+=wr*w.real-wi*w.imag
                nd_i[un]+=wr*w.imag+wi*w.real
        dp_r=nd_r; dp_i=nd_i
    return complex(dp_r[w0],dp_i[w0])

def G_arr_slow(n,w0,pts,t=T):
    """non-numba reference (for correctness check on small n)."""
    rho=RHO
    # dp[(j,u)] -> (re,im); iterate j
    dp={(0,0):(1.0+0j)}
    for j in range(0,n):
        nd={}
        jrho=j*rho
        if j==0: states=[(0,0)]
        else:
            umin=int(math.floor(jrho))+1
            if umin<0: umin=0
            states=[(j,u) for u in range(umin,j+1) if (j,u) in dp]
        # actually dp keyed by (j,u); simpler: dict u->val at current j
    return None

if __name__=='__main__':
    recs=[(485,306),(1539,971),(2593,1636)]
    for (k,d) in recs:
        s=3; L,w0,xL=xL_of(k,d,s)
        Knv=Kn(L,w0); Gdep=Gt(L,w0,T)
        fx=1.0; fy=math.exp(-LN3*xL)
        phase_dep=cmath.exp(-1j*T*(fx-fy))   # G_dep = phase_dep * G_arr^{w_t}
        # so G_arr^{w_t} ~ G_dep / phase_dep = G_dep * exp(+it(fx-fy))
        target=Gdep/cmath.exp(-1j*T*(fx-fy))  # = Gdep * exp(+it(fx-fy))
        print(f"k={k} L={L} xL={xL:.4f} |Gdep|={abs(Gdep):.4e} Kn={Knv:.4e}")
        print(f"   target G_arr^{{w_t}}/K = {target/Knv:.6f}")
        pts0=np.array([0.0])
        Gs=G_arr(L,w0,pts0,T,1,1e9)   # smooth arrival w_t, no truncation
        print(f"   SMOOTH arrival Garr/K={Gs/Knv:.6f}  diff_vs_target={abs(Gs-target)/Knv:.3e}")
        # truncation: w_t capped to =1 above Rcap
        for Rcap in [4,6,8,10,14]:
            Gtr=G_arr(L,w0,pts0,T,1,float(Rcap))
            print(f"   trunc R={Rcap}: Garr/K={Gtr/Knv:.6f}  "
                  f"diff_vs_smooth={abs(Gtr-Gs)/Knv:.3e}  3^-R={3.0**(-Rcap):.2e}")
        for (R,h) in [(8,0.5),(8,0.25),(12,0.25),(12,0.125)]:
            pts=build_wh(R,h)
            Garr=G_arr(L,w0,pts,T,0)
            print(f"   R={R} h~{h} #pts={len(pts)}  Garr/K={Garr/Knv:.6f}  "
                  f"diff_vs_target={abs(Garr-target)/Knv:.3e}  diff_vs_smooth={abs(Garr-Gs)/Knv:.3e}")
