"""Exact meander memory characteristic function via forward DP.

The infinite meander = height walk h-transformed by harmonic V:
  P_hat(x->x+beta) = rho V(x+beta)/V(x),  P_hat(x->x-1) = (1-rho) V(x-1)/V(x)
exactly stochastic by harmonicity. Track characteristic accumulator of
memory Y_T = sum 2^{-h(t)} in (U,D) lattice coords.
"""
import numpy as np, math
ALPHA=math.log2(3.0);BETA=ALPHA-1;rho=1/ALPHA

def build_survival(T,h0=0.0):
    # forward walk survival recursion — S(U,D) for height h0+U beta-D
    UMAX=T+4;DMAX=T+4
    U,D=np.meshgrid(np.arange(UMAX),np.arange(DMAX),indexing='ij')
    H=h0+U*BETA-D
    pos=H>1e-12
    S=pos.astype(float)
    for r in range(1,T+1):
        up=np.zeros_like(S);up[:-1,:]=S[1:,:]
        dn=np.zeros_like(S);dn[:,:-1]=S[:,1:]
        S=np.where(pos,rho*up+(1-rho)*dn,0.0)
    return S,h0,UMAX,DMAX

def meander_memory_char(T,Tsurv=600,h0=0.0,theta=2*math.pi/27):
    # harmonic table (finite-T survival ratios approximate V)
    S,hh0,UMAX,DMAX=build_survival(Tsurv,h0)
    def V(u,d):
        if 0<=u<UMAX and 0<=d<DMAX:return max(S[u,d],1e-30)
        return 1e-30
    # forward DP over steps: states (U,D), mass m and char accumulator F
    # start at height h0: (U,D)=(0,0)
    m=np.zeros((T+4,T+4));F=np.zeros((T+4,T+4),dtype=complex)
    m[0,0]=1.0;F[0,0]=1.0+0j
    for t in range(T):
        nm=np.zeros_like(m);nF=np.zeros_like(F)
        # heights at time t in this coord system: h0 + U beta - D
        for trans in range(2):
            pass
        # vectorized inner loops over U,D
        U,D=np.meshgrid(np.arange(m.shape[0]),np.arange(m.shape[1]),indexing='ij')
        H=h0+U*BETA-D
        g=np.power(2.0,-H)
        phase=np.exp(1j*theta*g)
        # meander transition probabilities per state
        Vcur=np.maximum(np.where((U<UMAX)&(D<DMAX),np.pad(S,((0,2),(0,2)))[:m.shape[0],:m.shape[1]],1e-30),1e-30)
        Vup=np.maximum(np.pad(S,((0,2),(0,2)))[1:m.shape[0]+1,:m.shape[1]],1e-30)
        Vdn=np.maximum(np.pad(S,((0,2),(0,2)))[:m.shape[0],1:m.shape[1]+1],1e-30)
        pup=rho*Vup/Vcur
        pdn=(1-rho)*Vdn/Vcur
        # normalize (harmonicity approximate due to finite-T table)
        tot=pup+pdn
        tot=np.where(tot>0,tot,1.0)
        pup/=tot;pdn/=tot
        # up-step: (U+1,D); memory accumulates 2^{-h(new state)} at new time
        Hup=h0+(U+1)*BETA-D
        gup=np.power(2.0,-Hup)
        phaseup=np.exp(1j*theta*gup)
        nm[1:,:]+=m[:-1,:]*pup[:-1,:]
        nF[1:,:]+=F[:-1,:]*pup[:-1,:]*phaseup[:-1,:]
        # down-step: (U,D+1)
        Hdn=h0+U*BETA-(D+1)
        gdn=np.power(2.0,-Hdn)
        phasedn=np.exp(1j*theta*gdn)
        nm[:,1:]+=m[:,:-1]*pdn[:,:-1]
        nF[:,1:]+=F[:,:-1]*pdn[:,:-1]*phasedn[:,:-1]
        m,nm2=nm,m
        m=nm;F=nF
    mass=m.sum();Ftot=F.sum()
    return mass,Ftot,Ftot/mass

if __name__=='__main__':
    import sys
    T=int(sys.argv[1]) if len(sys.argv)>1 else 100
    mass,Ftot,char=meander_memory_char(T)
    print(f'T={T}: total mass {mass:.6f}  memory char E[e^{{i theta Y}}] = {char:.5f}')
    print(f'  |char|={abs(char):.4f}  arg/pi={math.atan2(char.imag,char.real)/math.pi:.4f}')
    print(f'  compare left-edge simulation |phi_L(1/27)| ~ 0.694 (tmax 2000)')
