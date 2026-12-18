import numpy as np, math
RHO=math.log(2)/math.log(3); SIG2=RHO*(1-RHO); SIG=math.sqrt(SIG2)
a=1-RHO; b=RHO
# First-passage structure: death at step k requires S_{k-1} in (0,rho] on coset Z-(k-1)rho
# unique point c_k = 1-frac((k-1)rho) when frac((k-1)rho)>=a=1-rho
# overshoot y_k = rho - c_k = frac((k-1)rho) - a
# P(tau=k) = (1-rho)*q_{k-1}(0,c_k)
# verify against slc_fp.npy if it has P(tau=k)
import os
print(os.path.exists('slc_fp.npz'))
if os.path.exists('slc_fp.npz'):
    d=np.load('slc_fp.npz'); print(list(d.keys()))
    for k in d.keys():
        a_=d[k]; print(k,a_.shape,a_.dtype, a_[:5] if a_.ndim==1 else '')
