"""Height-started survival P_x(tau>n) for ONE x. Args: x N outprefix.
P_x(tau>n)=P(j_t>t*rho-x all t<=n), j_t~Bin(t,rho); boundary b_t=floor(t*rho-x)+1.
Writes 't P' rows at checkpoints to outprefix."""
import math, numpy as np, sys
ALPHA=math.log2(3.0); rho=1.0/ALPHA
x=float(sys.argv[1]); N=int(sys.argv[2]); outp=sys.argv[3]
CH=sorted(set([500,1000,2000,3000,5000,7000,10000,15000,20000,30000,50000]))
CH=[c for c in CH if c<=N]
dist=np.zeros(2);dist[0]=1.0
out=open(outp,'w'); ci=0; t0=__import__('time').time()
for t in range(1,N+1):
    new=np.empty(t+1)
    new[0]=(1-rho)*dist[0]
    new[1:t]=rho*dist[0:t-1]+(1-rho)*dist[1:t]
    new[t]=rho*dist[t-1]
    b=int(math.floor(t*rho-x))+1
    if b>0: new[:b]=0.0
    dist=new
    if ci<len(CH) and t==CH[ci]:
        out.write(f'{t} {float(dist.sum()):.10e}\n');out.flush();ci+=1
out.close()
print(f'x={x} N={N} done {__import__("time").time()-t0:.0f}s -> {outp}',flush=True)
