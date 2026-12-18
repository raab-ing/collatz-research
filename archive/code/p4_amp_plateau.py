import numpy as np, mpmath as mp
mp.mp.dps=50
data=np.loadtxt('p4_cseq_mpfr30k.txt')
NP=data.shape[0]-1
rho=mp.mpf('-0.1058925430250177153307918784')
Y01=1+mp.mpf('0.75')*rho
v5=[mp.mpf(x)/729 for x in (-224,-320,-240,-96,-16)]
# scaled amplitude A_p = p^{5/2} b_p ; check plateau for large p
print(' p        p^{5/2}*b_p        (should -> A ~ -2.7679)')
for p in [2000,5000,8000,12000,16000,20000,25000,29000]:
    corr=sum(v5[j]*mp.mpf(str(data[p-1,j])) for j in range(5))
    bp=mp.mpf(str(data[p,1]))+Y01*corr
    Ap=mp.mpf(p)**mp.mpf('2.5')*bp
    print(f'{p:6d}  {mp.nstr(Ap,20)}',flush=True)
# also fit A over a window accounting for rho^k oscillation: A_p = A + C*rho^p/p^{?}
# just report mean of last window
vals=[]
for p in range(25000,29500,50):
    corr=sum(v5[j]*mp.mpf(str(data[p-1,j])) for j in range(5))
    bp=mp.mpf(str(data[p,1]))+Y01*corr
    vals.append(mp.mpf(p)**mp.mpf('2.5')*bp)
print('mean A_p [25000,29500]:',mp.nstr(sum(vals)/len(vals),20))
print('min,max:',mp.nstr(min(vals),15),mp.nstr(max(vals),15))
