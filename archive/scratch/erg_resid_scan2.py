"""erg_resid_scan2.py — windowed exponent fits + phase analysis of resid."""
import math
import numpy as np

ALPHA = math.log(3.0)/math.log(2.0)
RHO = 1.0/ALPHA
MU = 1.9318131065
LOGLAM = math.log(MU**ALPHA)

m = 400000
T = np.load("T_prefix.npy")   # T[n]=sum_{v=1}^n a_v, n=0..m-1 ; logC(n+1)=T[n]
# use n in [2000, m-1]
ns = np.arange(1, m)
# T array index: T[n] for n<=m-1
def fit_beta(a,b):
    sel=(ns>=a)&(ns<b)
    nn=ns[sel]; y=T[nn]  # T[n]=sum_{v=1}^n a_v = logC(n+1)
    # fit y = c1*(n+1) + c2*log(n+1) + c3
    x1=(nn+1).astype(float); x2=np.log(nn+1)
    A=np.vstack([x1,x2,np.ones_like(x1)]).T
    cf,res,_,_=np.linalg.lstsq(A,y,rcond=None)
    return cf, res.size

print("windowed fits T[n]=c1(n+1)+c2 log(n+1)+c3 :")
for a,b in [(2000,10000),(10000,30000),(30000,100000),(100000,200000),(200000,300000),(300000,399998)]:
    cf,npts=fit_beta(a,b)
    print(f"  [{a},{b}] npts={npts}: c1-LOGLAM={cf[0]-LOGLAM:.3e} c2={cf[1]:.4f} c3={cf[2]:.4f}")

# resid at record-like phases: records m=d-2, {alpha m}->0.830075
# check {alpha n} for the resid scan points
print("\n{alpha n} and resid for scan n:")
for n in [10000,30000,100000,200000,300000,399998]:
    r = T[n] - (n+1)*LOGLAM + 1.5*math.log(n+1)
    print(f"  n={n}: resid={r:.4f}  {{alpha n}}={(ALPHA*n)%1:.4f}  {{alpha(n+1)}}={(ALPHA*(n+1))%1:.4f}")
