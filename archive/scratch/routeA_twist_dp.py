"""Verify z_{L,y} recurrence: twisted count Z(L,w)=sum_paths prod_p a(S_p).
a(S)=exp(-i*theta*3^{-S}), S_p = w_p - p*rho (clearance = centered walk pos).
Compare direct Feynman-Kac DP vs cycle-lemma kappa_z recurrence."""
import math, numpy as np
from numba import njit

RHO=math.log(2)/math.log(3); ALPHA=1.0/RHO
H2=-(RHO*math.log2(RHO)+(1-RHO)*math.log2(1-RHO)); MU=2.0**H2
THETA=2*math.pi/27.0   # same twist angle as sig_Phi? check fk_dp
UC=RHO/(1-RHO)

@njit(cache=True)
def twist_pot(S):
    return complex(math.cos(-THETA*(3.0**(-S))), math.sin(-THETA*(3.0**(-S))))

@njit(cache=True)
def dp_direct(Lmax,w0):
    """Z[L][w] complex twisted mass, C[L][w] count. Returns Z[C endpoint], C.
    Feynman-Kac: Z(L,w)=sum_{w'} Z(L-1,w')*a(V_{L-1}(w'))*T(w'->w).
    Twist applied at SOURCE (L-1,w') on arrival-> actually per-step at position.
    Simplify: weight each visited state (t,w_t) by a(S_t); product over t=0..L-1.
    Recurrence: Z(L,w)=sum_{w'}Z(L-1,w')*a(S_{L-1}(w'))*[stay/up]."""
    Zr=np.zeros(Lmax+2); Zi=np.zeros(Lmax+2)
    Cr=np.zeros(Lmax+2)
    # state (0,0): S_0 = 0 - 0 = 0
    Zr[0]=1.0; Zi[0]=0.0; Cr[0]=1.0
    for L in range(1,Lmax+1):
        wmin=int(math.floor(L*RHO))+1; wmax=L
        nZr=np.zeros(Lmax+2); nZi=np.zeros(Lmax+2); nCr=np.zeros(Lmax+2)
        for w in range(wmin,wmax+1):
            # predecessors w' = w (stay,0-step) and w'=w-1 (up,+1 step)
            # twist at source (L-1,w') : S_{L-1}=w'-(L-1)rho
            for wp in (w,w-1):
                if wp<0 or wp>L-1: continue
                # check wp valid at L-1
                wminp=(int(math.floor((L-1)*RHO))+1) if (L-1)>=1 else 0
                if wp<wminp: continue
                S=wp-(L-1)*RHO
                a=twist_pot(S)
                # count part
                nCr[w]+=Cr[wp]
                # twisted part: Z(L-1,wp)*a(S)
                nZr[w]+=Zr[wp]*a.real-Zi[wp]*a.imag
                nZi[w]+=Zr[wp]*a.imag+Zi[wp]*a.real
        Zr,Zi,Cr=nZr,nZi,nCr
    return Zr[w0]+1j*Zi[w0], Cr[w0]

if __name__=='__main__':
    # endpoint w0: pick L and w0 = L*rho + y for some clearance y
    for L in [50,100,200]:
        for y in [1.0,2.0,3.0]:
            w0=int(round(L*RHO+y))
            Z,C=dp_direct(L,w0)
            print(f'L={L} y={y} w0={w0}: C={C:.4e} Z={Z:.4e} ET=Z/C={Z/C:.5f}')
