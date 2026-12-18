import numpy as np, math, sys
# w_k = P(Bin(k-1,p) = floor(k p)), k>=1, via sliding-window pmf DP.
p=1.0/math.log2(3.0); N=int(sys.argv[1]) if len(sys.argv)>1 else 100000
W=14
# pmf dict for Bin(k-1) centered near j_{k-1}; store as dict j->prob
def jof(k): return int(math.floor(k*p))
pmf={0:1.0}   # Bin(0): j=0
ws=np.zeros(N+2)
# at step k we need pmf of Bin(k-1) at j_k=floor(kp); window must cover [j_k-1-W, j_k+W]
# maintain pmf covering [cur_lo, cur_hi]
lo,hi= -W-2, W+2
for k in range(1,N+1):
    jk=jof(k)
    # ensure coverage [jk-1-W, jk+W]
    need_lo,need_hi=jk-1-W, jk+W
    # extend pmf if needed (values outside are ~0 but recurrence needs them; treat missing as 0)
    ws[k]=pmf.get(jk,0.0)
    # build pmf for Bin(k) on [jof(k+1)-W-1, jof(k+1)+W+1]
    jn=jof(k+1)
    nlo,nhi=jn-W-1, jn+W+1
    npm={}
    for j in range(nlo,nhi+1):
        a=pmf.get(j,0.0); b=pmf.get(j-1,0.0)
        v=(1-p)*a+p*b
        if v!=0.0: npm[j]=v
    pmf=npm
print('w_1..5:',ws[1:6])
print('sum check ~', sum(ws[2:N+1]))
np.save('audit_wk.npy',ws)
# delta_+ series
sig2=p*(1-p); sig=math.sqrt(sig2); phi0=1/math.sqrt(2*math.pi)
zeta_half=-1.4603545088095868
k=np.arange(1,N+1)
# sum_{k>=1}[sig2 w_k - sig phi0/sqrt(k)]  -- need tail k>N modeled
S=np.sum(sig2*ws[1:N+1]-sig*phi0/np.sqrt(k))
print('partial sum k<=N of bracket =',S)
# tail k>N: bracket ~ sig2*w_k - sig phi0/sqrt(k); w_k ~ phi0/(sig sqrt(k-1))*(1+..) ~ sig phi0/sqrt(k)*(1+O(1/k))
# so bracket ~ O(k^{-3/2}); estimate tail ~ C * sum k^{-3/2} ~ 2C/sqrt(N); need C.
# w_k ~ (1/(sig sqrt(2pi (k-1)))) exp(...) ~ phi0/(sig sqrt(k)) (1 + c1/k)
# sig2 w_k ~ sig2 phi0/(sig sqrt k)(1+c1/k)= sig phi0/sqrt k (1+c1/k); bracket ~ sig phi0 c1 k^{-3/2}
# c1 from Edgeworth ~ O(1); tail ~ 2 sig phi0 c1 /sqrt(N) ~ small; estimate numerically later.
delta=(1-2*p)/6 - sig*phi0*zeta_half - S
print('delta_+ partial (no tail) =',delta)
print('file delta 0.16828278 | biased-data delta 0.16852458')
