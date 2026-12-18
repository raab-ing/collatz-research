"""erg_exponents.py — fit logC = c1 m + c2 log m + c3 for various g-words.
Tests whether -3/2 is universal (critical Lukasiewicz) across environments.
"""
import math
import numpy as np
from erg_mu import dp_mu, compute_g_word, ALPHA

def logC_at(m, g):
    H=int(4.0*math.sqrt(m*math.log(max(m,3)))+150)
    lc,_,_=dp_mu(m,g,H)
    return lc

def fit_exp(ms, lcs):
    # logC = c1*m + c2*log(m) + c3 ; use all points LSQ
    x1=np.array(ms,dtype=float); x2=np.log(np.array(ms,dtype=float)); y=np.array(lcs)
    A=np.vstack([x1,x2,np.ones_like(x1)]).T
    cf,_,_,_=np.linalg.lstsq(A,y,rcond=None)
    pred=A@cf
    return cf, np.std(y-pred)

ms=[8000,16000,32000,64000]
print("=== g=(2,1) alternating ===")
g=np.tile([2,1],max(ms)//2+1)[:max(ms)-1].astype(np.int64)
lcs=[logC_at(m,g[:m-1]) for m in ms]
for m,lc in zip(ms,lcs): print(f"  m={m} logC={lc:.3f}")
cf,rms=fit_exp(ms,lcs); print(f"  fit: c1={cf[0]:.6f} c2={cf[1]:.4f} c3={cf[2]:.4f} rms={rms:.4f}")

print("=== g=(2,2,1) period3 ===")
g=np.tile([2,2,1],max(ms)//3+1)[:max(ms)-1].astype(np.int64)
lcs=[logC_at(m,g[:m-1]) for m in ms]
cf,rms=fit_exp(ms,lcs); print(f"  fit: c1={cf[0]:.6f} c2={cf[1]:.4f} c3={cf[2]:.4f} rms={rms:.4f}")

print("=== g=(2,2,2,1) period4 ===")
g=np.tile([2,2,2,1],max(ms)//4+1)[:max(ms)-1].astype(np.int64)
lcs=[logC_at(m,g[:m-1]) for m in ms]
cf,rms=fit_exp(ms,lcs); print(f"  fit: c1={cf[0]:.6f} c2={cf[1]:.4f} c3={cf[2]:.4f} rms={rms:.4f}")

print("=== Sturmian (mechanical word, m up to 64000) ===")
lcs=[]
for m in ms:
    L=int(round(m*ALPHA-0.83))
    gg=compute_g_word(m,L)
    lcs.append(logC_at(m,gg))
cf,rms=fit_exp(ms,lcs); print(f"  fit: c1={cf[0]:.6f} c2={cf[1]:.4f} c3={cf[2]:.4f} rms={rms:.4f}")
for m,lc in zip(ms,lcs): print(f"  m={m} logC={lc:.3f}")
