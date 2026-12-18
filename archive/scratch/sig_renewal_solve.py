"""sig_renewal_solve.py — solve the renewal equation (I-T)B = (3/2)A on the
clearance half-line, continuum version, to test whether B/A is bounded on the
certificate range y in (0,8].

T f(y) = (1-rho) f(y+rho) + rho f(y+rho-1),  rho=log_3 2.
Killed boundary: f(y)=0 for y<=0 (predecessor y+rho-1 = y-(1-rho) <0 dropped).
A(y) = V_asc(y) (T-harmonic renewal function, tabulated).

Discretize y on a fine grid [dy, Y]; T via linear interpolation; the term
sampling y'>Y uses linear extrapolation from the top (B grows ~y^3 at infty,
but we only care about y<=8 << Y so boundary influence is negligible).
Solve (I-T)B = (3/2)A as a dense linear system (moderate N).
"""
import math
import numpy as np

RHO = math.log(2)/math.log(3)
W_STAY = 1.0-RHO      # weight on f(y+rho)
W_UP   = RHO         # weight on f(y+rho-1) = f(y-(1-rho))

# load V_asc grid
vg = np.load('scratch/V_renewal_grid.npy')
XG, VG = vg[0], vg[1]
def Vasc(y):
    return float(np.interp(y, XG, VG, left=VG[0], right=VG[-1]))

def solve(dy=0.02, Y=60.0):
    N = int(round(Y/dy))
    ys = (np.arange(N)+1)*dy          # y_i = (i+1) dy, i=0..N-1, y in (0,Y]
    # interpolation helper: value of f at arbitrary t, f=0 for t<=0,
    # linear extrapolation beyond Y using last two grid values.
    def interp_indices(t):
        # returns (i0, frac) s.t. t ~ ys[i0]*(1-frac)+ys[i0+1]*frac  (clamped)
        pos = t/dy - 1.0              # continuous index (0-based)
        if pos <= -1.0:               # t <= 0
            return None
        if pos >= N-1.0:              # beyond top: extrapolate flag
            return 'extrap'
        i0 = int(math.floor(pos))
        fr = pos - i0
        return (i0, fr)
    # Build dense matrix M = I - T  (N x N).  Each row i: B(y_i) - sum w f(pred).
    # T row has contributions at y_i+rho (w=W_STAY) and y_i+rho-1 (w=W_UP).
    # We accumulate into dense A (N,N).  N~3000 -> 9M entries ~72MB, solve O(N^3)
    # too slow; instead use banded structure via scipy-free banded LU is complex.
    # -> Use moderate N and np.linalg.solve.
    A = np.zeros((N,N))
    rhs = np.zeros(N)
    for i,y in enumerate(ys):
        A[i,i] += 1.0
        rhs[i] = 1.5*Vasc(y)
        # predecessor 1: y+rho, weight W_STAY  -> (I-T): -W_STAY * interp
        for (t,w) in ((y+RHO, W_STAY), (y+RHO-1.0, W_UP)):
            r = interp_indices(t)
            if r is None:
                continue               # killed (t<=0): f=0, contributes nothing
            if r=='extrap':
                # linear extrapolation using top two grid values: f(t) ~ f[-1] + (t-Y)/dy*(f[-1]-f[-2])
                # coefficient on f[N-1] and f[N-2]
                slope = 1.0/dy
                # f(t) = f_{N-1} + (t - ys[N-1])/dy * (f_{N-1}-f_{N-2})
                #      = f_{N-1}*(1+(t-ys[N-1])/dy) + f_{N-2}*(-(t-ys[N-1])/dy)
                c1 = 1.0 + (t-ys[N-1])/dy
                c0 = -(t-ys[N-1])/dy
                A[i,N-1] += -w*c1
                if N-2>=0: A[i,N-2] += -w*c0
                continue
            i0,fr = r
            # f(t) = (1-fr) f[i0] + fr f[i0+1]  (i0+1 may be N -> extrap handled above)
            if i0+1 < N:
                A[i,i0]   += -w*(1.0-fr)
                A[i,i0+1] += -w*fr
            else:
                A[i,i0] += -w*(1.0-fr)
    B = np.linalg.solve(A, rhs)
    return ys, B

if __name__=='__main__':
    import sys
    dy=float(sys.argv[1]) if len(sys.argv)>1 else 0.05
    Y=float(sys.argv[2]) if len(sys.argv)>2 else 60.0
    ys,B = solve(dy,Y)
    A=np.array([Vasc(y) for y in ys])
    # report B/A on certificate range and growth
    print(" y      B(y)      A(y)     B/A      B/y^2   B/y^3")
    for y in [0.2,0.5,1.0,2.0,3.0,4.0,5.0,6.0,7.0,8.0]:
        i=int(round(y/dy))-1
        if 0<=i<len(ys):
            print(f"{ys[i]:6.2f} {B[i]:10.4f} {A[i]:9.4f} {B[i]/A[i]:9.4f} {B[i]/ys[i]**2:9.4f} {B[i]/ys[i]**3:9.5f}")
    # tail behavior
    print("tail y,B:", [(round(ys[i],1),round(B[i],2)) for i in range(len(ys)-6,len(ys))])
