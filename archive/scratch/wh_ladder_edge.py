"""Ladder epoch GF edge: 1 - f_+(e^{-s}), 1 - f_-(e^{-s}) ~ c s^{1/2}.

fplus[n]=P(T+ = n), fminus[n]=P(T- = n)  (strict ladder epochs of V).
1 - f_+(z) = E[1 - z^{T+}] = sum_n fplus[n] (1 - z^n).
For z=e^{-s}: D(s)=sum_n fplus[n](1-e^{-ns}) ~ c_{1/2} s^{1/2} + ... since
P(T+>n)~c n^{-1/2}  =>  E[1-e^{-sT+}] ~ s^{1/2}.
"""
import numpy as np, math, sys
sys.path.insert(0,'scratch')
from wh_dp import dp_ladder

nmax = int(sys.argv[1]) if len(sys.argv)>1 else 40000
fp,fm,mw = dp_ladder(nmax)
print('nmax',nmax,'sum fp',fp.sum(),'sum fm',fm.sum())
np.savez('scratch/wh_ladder_%d.npz'%nmax, fplus=fp, fminus=fm)

n = np.arange(1,nmax+1)
# tail P(T+>n) estimate: 1 - cumsum
cs = np.cumsum(fp); cm=np.cumsum(fm)
for t in [1000,5000,10000,20000,40000]:
    if t<=nmax: print('  P(T+>%d)=%.5f  P(T->%d)=%.5f  *(sqrt) %.4f %.4f'%(t,1-cs[t-1],t,1-cm[t-1],(1-cs[t-1])*math.sqrt(t),(1-cm[t-1])*math.sqrt(t)))

ss = np.array([3e-4,5e-4,7e-4,1e-3,1.5e-3,2e-3,3e-3,5e-3,7e-3,1e-2,1.5e-2,2e-2,3e-2,5e-2])
for name,f in [('f+',fp),('f-',fm)]:
    D=np.array([np.sum(f[1:]*(-np.expm1(-n*sv))) for sv in ss])
    # fit D = C0 + c s^.5 + c1 s + c1.5 s^1.5 over a window
    print(name,'D(s) values:')
    for sv,dv in zip(ss,D): print('   s=%.0e  D=%.6e  D/s^.5=%.4f'%(sv,dv,dv/math.sqrt(sv)))
