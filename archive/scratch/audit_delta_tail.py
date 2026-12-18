import numpy as np, math
# delta_+ series tail: need w_k for k in (30000, ~2e5] via full pmf DP is O(N^2).
# Instead use Edgeworth for w_k at large k (accurate to rel O(k^-1)).
p=1.0/math.log2(3.0); sig2=p*(1-p); sig=math.sqrt(sig2)
phi0=1/math.sqrt(2*math.pi); zeta_half=-1.4603545088095868
k3=p*(1-p)**3-(1-p)*p**3   # E[X^3]=kappa3
kap4=None
# standardized cumulants: lambda3=k3/sig^3, lambda4=k4/sig^4
# X in {1-p w.p. p, -p w.p. 1-p}: moments
m2=sig2
# E[X^4]= p(1-p)^4+(1-p)p^4 = p(1-p)[(1-p)^3+p^3]
m4=p*(1-p)**3+(1-p)*p**3
# careful: E[X^4]= p*(1-p)^4 + (1-p)*(-p)^4 = p(1-p)^4+(1-p)p^4
m4=p*(1-p)**4+(1-p)*p**4
lam3=m4*0+m2*(1-2*p)/sig2**1.5  # placeholder
# standardized third cumulant = E[X^3]/sig^3 ; E[X^3]=p(1-p)^3-(1-p)p^3
EX3=p*(1-p)**3-(1-p)*p**3
lam3=EX3/sig2**1.5
# fourth cumulant k4 = EX4 - 3 sig^4
EX4=p*(1-p)**4+(1-p)*p**4
k4=EX4-3*sig2**2
lam4=k4/sig2**2
def He(n,x):
    if n==0: return 1.0
    if n==1: return x
    a,b=1.0,x
    for i in range(2,n+1): a,b=b,x*b-i*a
    return b
def w_edge(k):
    # P(Bin(k-1,p)=j_k), j_k=floor(kp); n=k-1, mean np=(k-1)p, var n sig2
    n=k-1; j=int(math.floor(k*p))
    u=(j-n*p)/(sig*math.sqrt(n))
    # Edgeworth pmf: (1/(sig sqrt(2 pi n))) exp(-u^2/2)[1+ lam3 He3(u)/(6 sqrt n)+ (lam4 He4/24+lam3^2 He6/72)/n]
    ph=math.exp(-u*u/2)/math.sqrt(2*math.pi)
    corr=1+lam3*He(3,u)/(6*math.sqrt(n))+(lam4*He(4,u)/24+lam3**2*He(6,u)/72)/n
    return ph/(sig*math.sqrt(n))*corr
# verify against exact ws at moderate k
ws=np.load('audit_wk2.npy')
for k in [5000,10000,20000,29999]:
    print('k=%d exact=%.8e edge=%.8e rel=%.2e'%(k,ws[k],w_edge(k),w_edge(k)/ws[k]-1))
# tail sum of bracket for k in (30000, 300000]
sig=sig
br_tail=0.0
for k in range(30001,300001):
    wk=w_edge(k)
    br=sig2*wk-sig*phi0/math.sqrt(k)
    br_tail+=br
print('bracket tail (30000,300000] ~',br_tail)
# beyond 300000 ~ integral ~ C k^-3/2 -> ~2C/sqrt(3e5); estimate C from last values
print('br at 3e5 ~',sig2*w_edge(300000)-sig*phi0/math.sqrt(300000))
