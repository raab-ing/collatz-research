"""sig_renewal_solve2.py — solve (I-T)B=(3/2)A allowing POLYNOMIAL growth.

B ~ c*y^3 at infinity (since (I-T) lowers poly degree by 2: (I-T)y^3 ~ -3 sig^2 y).
We discretize y in (0,Y], B=0 for y<=0, and for y'>Y impose B(y') ~ B(Y)*(y'/Y)^3
(cubic extrapolation).  Solve dense (I-T)B=(3/2)A.  Report B/A on y<=8 for
several Y to check stability (boundary at Y should not affect y<=8).
"""
import math, sys
import numpy as np

RHO = math.log(2)/math.log(3); W_STAY=1.0-RHO; W_UP=RHO
SIG2=RHO*(1-RHO)
vg=np.load('scratch/V_renewal_grid.npy'); XG,VG=vg[0],vg[1]
def Vasc(y): return float(np.interp(y,XG,VG,left=VG[0],right=VG[-1]))

def solve(dy,Y,cubic=True):
    N=int(round(Y/dy)); ys=(np.arange(N)+1)*dy
    # index of y: i -> ys[i]=(i+1)dy.  interp at arbitrary t:
    def coeffs(t):
        # returns list of (grid_index, weight) approximating f(t); f=0 t<=0
        pos=t/dy-1.0
        if pos<=-1.0: return []
        if pos>=N-1.0:
            # beyond top: cubic extrapolation f(t) ~ f[N-1]*(t/ys[N-1])^3
            base=ys[N-1]
            rat=(t/base)**3
            return [(N-1,rat)]
        i0=int(math.floor(pos)); fr=pos-i0
        if i0+1<N: return [(i0,1-fr),(i0+1,fr)]
        return [(i0,1-fr)]
    A=np.zeros((N,N)); rhs=np.zeros(N)
    for i,y in enumerate(ys):
        A[i,i]+=1.0; rhs[i]=1.5*Vasc(y)
        for (t,w) in ((y+RHO,W_STAY),(y+RHO-1.0,W_UP)):
            for (j,cw) in coeffs(t):
                A[i,j]+=-w*cw
    B=np.linalg.solve(A,rhs)
    return ys,B

if __name__=='__main__':
    for Y in [40.0, 80.0]:
        dy=0.1
        ys,B=solve(dy,Y)
        Av=np.array([Vasc(y) for y in ys])
        print(f'--- Y={Y} ---')
        print(' y      B(y)       A(y)      B/A       B/y^3')
        for y in [0.3,0.5,1.0,2.0,3.0,4.0,5.0,6.0,7.0,8.0,12.0,20.0]:
            i=int(round(y/dy))-1
            if 0<=i<len(ys):
                print(f'{ys[i]:6.2f} {B[i]:11.4f} {Av[i]:9.4f} {B[i]/Av[i]:10.4f} {B[i]/ys[i]**3:10.5f}')
