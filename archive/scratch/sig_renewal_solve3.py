"""sig_renewal_solve3.py — solve (I-T)B=(3/2)A via B = c*y^3 + Bt.

(I-T) lowers polynomial degree by 2, so B ~ c y^3.  Choose c to cancel the
leading y-term of (3/2)A, leaving a BOUNDED residual RHS for Bt.
(I-T)(c y^3) = c*(y^3 - E[(y+xi)^3]) = c*(-3 sig2 y - kappa3)  [E[xi]=0]
             = c*(-0.69857 y - 0.06098)
(3/2)A ~ 1.5 * Vasc ~ 1.5*3.4564*y = 5.1846 y  =>  c = -5.1846/0.69857 = -7.4221

Solve (I-T) Bt = 1.5*Vasc(y) - c*(-0.69857 y - 0.06098),  Bt bounded,
Bt=0 for y<=0, Bt~const beyond Y.  Check Bt bounded on y<=8.
"""
import math, sys
import numpy as np

RHO=math.log(2)/math.log(3); W_STAY=1-RHO; W_UP=RHO
SIG2=RHO*(1-RHO); K3=(1-RHO)*(RHO**3)+RHO*((-(1-RHO))**3)  # E[xi^3]
# careful: xi = +rho wp (1-rho), -(1-rho) wp rho
K3=(1-RHO)*(RHO**3)+RHO*((-(1-RHO))**3)
vg=np.load('scratch/V_renewal_grid.npy'); XG,VG=vg[0],vg[1]
def Vasc(y): return float(np.interp(y,XG,VG,left=VG[0],right=VG[-1]))

# cubic coefficient c: match leading y of (3/2)A.
# Vasc slope ~ 1/E[H+] ; E[H+]=0.28944 -> slope 3.4564.  Use tabulated large-y slope.
slope=(VG[-1]-VG[-2])/(XG[-1]-XG[-2])
lead=1.5*slope                       # leading coeff of (3/2)A ~ lead*y
c= -lead/(3*SIG2)                    # since (I-T)(c y^3) ~ -3 sig2 c y
print('Vasc large-y slope=%.5f  lead=%.5f  c=%.5f'%(slope,lead,c))

def rhs_resid(y):
    # (3/2)A - (I-T)(c y^3);  (I-T)(c y^3)= c*(-3 sig2 y - K3)
    return 1.5*Vasc(y) - c*(-3*SIG2*y - K3)

def solve(dy,Y):
    N=int(round(Y/dy)); ys=(np.arange(N)+1)*dy
    def coeffs(t):
        pos=t/dy-1.0
        if pos<=-1.0: return []
        if pos>=N-1.0:
            return [(N-1,1.0)]          # bounded: freeze at top value
        i0=int(math.floor(pos)); fr=pos-i0
        if i0+1<N: return [(i0,1-fr),(i0+1,fr)]
        return [(i0,1-fr)]
    A=np.zeros((N,N)); rhs=np.zeros(N)
    for i,y in enumerate(ys):
        A[i,i]+=1.0; rhs[i]=rhs_resid(y)
        for (t,w) in ((y+RHO,W_STAY),(y+RHO-1.0,W_UP)):
            for (j,cw) in coeffs(t):
                A[i,j]+=-w*cw
    Bt=np.linalg.solve(A,rhs)
    return ys,Bt

if __name__=='__main__':
    for Y in [40.0,80.0]:
        dy=0.1; ys,Bt=solve(dy,Y)
        Av=np.array([Vasc(y) for y in ys])
        B=c*ys**3+Bt
        print(f'--- Y={Y} ---   (B=c*y^3+Bt, c={c:.4f})')
        print(' y      Bt(y)      B(y)=cy^3+Bt   A(y)     B/A')
        for y in [0.3,0.5,1.0,2.0,3.0,4.0,5.0,6.0,7.0,8.0,12.0,20.0,30.0]:
            i=int(round(y/dy))-1
            if 0<=i<len(ys):
                print(f'{ys[i]:6.2f} {Bt[i]:10.4f} {B[i]:12.4f} {Av[i]:9.4f} {B[i]/Av[i]:10.4f}')
