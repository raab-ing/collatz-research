import numpy as np, math
p=1.0/math.log2(3.0); sig2=p*(1-p); sig=math.sqrt(sig2)
c=sig/math.sqrt(2*math.pi); phi0=1/math.sqrt(2*math.pi)
# w_k = P(Bin(k-1,p)=floor(kp)) via exact ratio recurrence (float64)
N=301994
w=np.empty(N+1); w[1]=1.0  # Bin(0)=0=floor(p)=0 always
jk_prev=int(math.floor(1*p))
for k in range(1,N):
    jk=int(math.floor(k*p)); jk1=int(math.floor((k+1)*p))
    if jk1==jk+1:
        w[k+1]=w[k]*(k*p)/jk1
    else:
        w[k+1]=w[k]*(k*(1-p))/(k-jk)
# check a few against direct binomial
from math import comb, lgamma
def binom_pmf(km1,j):
    return math.exp(lgamma(km1+1)-lgamma(j+1)-lgamma(km1-j+1)+j*math.log(p)+(km1-j)*math.log(1-p))
for k in [2,3,10,100,1000,301994]:
    j=int(math.floor(k*p))
    exact=binom_pmf(k-1,j)
    print('k=%d w=%.10e exact=%.10e rel=%.2e'%(k,w[k],exact,(w[k]/exact-1)))
S=np.cumsum(w[1:N+1])
print('sum w_k (k=1..N) = %.14f'%S[N])
# d_N per section 8
dN=(1-2*p)/6 - sig2*S[N] + c*(2*math.sqrt(N)+1/(3*math.sqrt(N)))
print('d_N = %.10f'%dN)
# error bound (16): need b_N^* = sum_{Q_j<N} floor((Q_{j+1}-1)/Q_j)
# CF denominators of p
x=p; qs=[]
for _ in range(60):
    a=int(x); qs.append(a); x=1/(x-a)
    if x>1e15: break
Q=[1,1]
for a in qs: Q.append(a*Q[-1]+Q[-2])
Q=Q[2:]  # denominators
print('num convergent denoms:',len(Q),'first few:',Q[:8],'last<=N:',max(q for q in Q if q<=N))
bNs=sum((Q[i+1]-1)//Q[i] for i in range(len(Q)-1) if Q[i]<N and i+1<len(Q))
print('b_N^* =',bNs)
err=(c/N**1.5)*(7+(bNs+2)/(4*sig2))
print('err bound = %.3e'%err)
print('delta_+ in [%.10f, %.10f]'%(dN-err,dN+err))
K_lo=(dN-err)/sig; K_hi=(dN+err)/sig
print('K in [%.10f, %.10f]'%(K_lo,K_hi))
