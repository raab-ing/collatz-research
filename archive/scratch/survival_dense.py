"""Dense survival P_x(tau>n) for EVERY n up to N. Args: x N outprefix.
Writes 'n P' for all n (or every k-th if K given)."""
import math, numpy as np, sys
ALPHA=math.log2(3.0); rho=1.0/ALPHA
x=float(sys.argv[1]); N=int(sys.argv[2]); outp=sys.argv[3]
K=int(sys.argv[4]) if len(sys.argv)>4 else 1
dist=np.zeros(2);dist[0]=1.0
out=open(outp,'w')
for t in range(1,N+1):
    new=np.empty(t+1)
    new[0]=(1-rho)*dist[0]
    new[1:t]=rho*dist[0:t-1]+(1-rho)*dist[1:t]
    new[t]=rho*dist[t-1]
    b=int(math.floor(t*rho-x))+1
    if b>0: new[:b]=0.0
    dist=new
    if t%K==0 or t==N:
        out.write(f'{t} {float(dist.sum()):.10e}\n')
out.close()
print(f'x={x} N={N} K={K} done -> {outp}',flush=True)
