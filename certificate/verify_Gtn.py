"""verify_Gtn.py — independently compute G_{t,n}(0,x_L) and K_n for the
killed pinned rho-walk, and test the reduction
    Phi = exp(-i t (f(x)-f(y))) * G_{t,n}/K_n ,  t=pi/18, f(z)=3^{-z}.

Walk: n=L steps, increments +a=+(1-rho) [up, prob rho] / -b=-rho [down, prob 1-rho].
Position after j steps Z_j = u_j - j*rho  (u_j = #up-steps), survival Z_j>0.
Pin: Z_n = y = x_L = w0 - L*rho  =>  u_n = w0 = d-2.
Potential: prod_{j=0}^{n-1} exp(-i t 3^{-Z_j})   (departure positions).

DP over u (up-count). dp[u] at time j = weighted sum ending at (j,u).
Transition from (j,u): up -> (j+1,u+1) prob rho ; down -> (j+1,u) prob 1-rho.
Weight e^{-it f(z)} applied at departure (j,u) before moving, j=0..n-1.
"""
import math, sys, cmath
import numpy as np
from numba import njit

sys.path.insert(0,'.')
from sig_Phi_expansion import phi_of, RHO

T = math.pi/18.0
LN3 = math.log(3.0)

def fpot(z):
    # 3^{-z}; z>0 here. underflow to 0 for large z is fine.
    return math.exp(-LN3*z)

@njit(cache=True)
def Gt(n, w0, t):
    """Return (K_n, G_{t,n}) at pin u_n=w0, survival u_j>j*rho.
    dp arrays indexed by u=0..j.  We carry complex weight."""
    rho=RHO
    dp_r=np.zeros(n+2); dp_i=np.zeros(n+2)
    # j=0: u=0, z=0. weight applied once in the j=0 loop iteration below.
    dp_r[0]=1.0; dp_i[0]=0.0
    for j in range(0,n):
        nd_r=np.zeros(n+2); nd_i=np.zeros(n+2)
        jrho=j*rho
        # u ranges ceil(jrho)..j  (z=u-jrho>0).  u=j+? cap at j (can't exceed steps)
        if j==0:
            umin=0; umax=0
        else:
            umin=int(math.floor(jrho))+1
            if umin<0: umin=0
            umax=j  # u<=j
        for u in range(umin,umax+1):
            zr=dp_r[u]; zi=dp_i[u]
            if zr==0.0 and zi==0.0: continue
            z=u-jrho
            fz=math.exp(-LN3*z) if z<700.0/LN3 else 0.0
            # departure weight exp(-i t fz)
            ang=-t*fz
            cw=math.cos(ang); sw=math.sin(ang)
            wr=zr*cw-zi*sw; wi=zr*sw+zi*cw
            # up -> (j+1,u+1) prob rho ; down -> (j+1,u) prob 1-rho
            # unweighted kernel K_n uses t=0 -> weight 1; handled by caller passing t and
            # also computing K separately. Here single pass with given t.
            nd_r[u+1]+=wr*rho;   nd_i[u+1]+=wi*rho
            nd_r[u]  +=wr*(1-rho); nd_i[u]+=wi*(1-rho)
        dp_r=nd_r; dp_i=nd_i
    # pin u_n=w0, position z_n=w0-n*rho = x_L
    return complex(dp_r[w0],dp_i[w0])

@njit(cache=True)
def Kn(n,w0):
    # untwisted killed pinned count (real). same DP, weight 1, real.
    rho=RHO
    dp=np.zeros(n+2); dp[0]=1.0
    for j in range(0,n):
        nd=np.zeros(n+2)
        jrho=j*rho
        if j==0:
            umin=0; umax=0
        else:
            umin=int(math.floor(jrho))+1
            if umin<0: umin=0
            umax=j
        for u in range(umin,umax+1):
            v=dp[u]
            if v==0.0: continue
            nd[u+1]+=v*rho
            nd[u]  +=v*(1-rho)
        dp=nd
    return dp[w0]

def xL_of(k,d,s):
    L=k-1-s; w0=d-2
    return L,w0,(d-2)-L*RHO

if __name__=='__main__':
    # test records
    recs=[(485,306),(1539,971),(2593,1636),(3647,2301),(4701,2966)]
    for (k,d) in recs:
        for s in [3]:
            L,w0,xL=xL_of(k,d,s)
            Knv=Kn(L,w0)
            G=Gt(L,w0,T)
            phi,Lret=phi_of(k,d,s)
            # reduction: G_{t,n} =?= D * exp(i t (f(x)-f(y))) , D=Phi*K_n
            # f(x)=f(0)=1, f(y)=f(xL)
            fx=1.0; fy=math.exp(-LN3*xL)
            phase=cmath.exp(1j*T*(fx-fy))
            lhs=G
            rhs=phi*Knv*phase
            rel=abs(lhs-rhs)/max(abs(lhs),1e-300)
            print(f"k={k} d={d} s={s} L={L} w0={w0} xL={xL:.6f}")
            print(f"   Kn={Knv:.6e}  |G|={abs(G):.6e}  |Phi*K|={abs(phi)*Knv:.6e}")
            print(f"   Phi={phi:.6f}")
            print(f"   G_{{t,n}}={G:.6e}   Phi*K*phase={rhs:.6e}   rel={rel:.3e}")
            # also G/K vs Phi*phase^{-1}? check ratio G/(K*phase)=Phi ?
            ratio=G/(Knv*phase)
            print(f"   G/(K*phase)={ratio:.6f}  vs Phi={phi:.6f}  diff={abs(ratio-phi):.3e}")
