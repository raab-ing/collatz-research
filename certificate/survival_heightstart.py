"""Height-started survival P_x(tau>n) for the two-valued walk V_t=j_t-t*rho.

P_x(tau>n) = P( j_t > t*rho - x for all t<=n ), j_t~Bin(t,rho).
j_t integer => boundary b_t(x) = floor(t*rho - x)+1.
Asymptotic claim: P_x(tau>n) ~ V(x) * c * n^{-1/2}  (renewal factorization).
We compute P_x for a grid of x and n, extract P*sqrt(n)/V(x) -> const.
"""
import math, numpy as np, sys, time, json

ALPHA=math.log2(3.0); rho=1.0/ALPHA
N=int(sys.argv[1]) if len(sys.argv)>1 else 30000
# x grid: cover [0.4, 16] plus fine near 0
XS=[0.3,0.5,0.75,1.0,1.5,2.0,2.5,3.0,4.0,5.0,6.0,7.0,8.0,9.0,10.0,12.0,14.0,16.0]
# checkpoints
CH=[1000,3000,10000,30000]
CH=[c for c in CH if c<=N]

# load V(x) renewal function computed in R1b (grid file if present)
import os
Vtab=None
for cand in ['scratch/V_table.json','scratch/V_grid.npy','data/V_table.json']:
    if os.path.exists(cand):
        Vtab=cand;break
print('Vtab:',Vtab)

t0=time.time()
# For each x run survival DP; record P(tau>n)*sqrt(n) at checkpoints
results={x:[] for x in XS}
# Precompute boundary b_t(x)=floor(t*rho-x)+1 for all t,x -> array [T, len(XS)]
T=N
bb=np.floor((np.arange(1,T+1)[:,None]*rho)-np.array(XS)[None,:])+1  # int
for xi,x in enumerate(XS):
    bcol=bb[:,xi]
    dist=np.zeros(2);dist[0]=1.0
    ci=0
    for t in range(1,T+1):
        new=np.empty(t+1)
        new[0]=(1-rho)*dist[0]
        new[1:t]=rho*dist[0:t-1]+(1-rho)*dist[1:t]
        new[t]=rho*dist[t-1]
        b=int(bcol[t-1])
        if b>0: new[:b]=0.0
        dist=new
        if ci<len(CH) and t==CH[ci]:
            results[x].append((t,float(dist.sum())))
            ci+=1
    print(f'x={x}: done {time.time()-t0:.0f}s',flush=True)

# load V(x) via interpolation from renewal data if available; else report raw P*sqrt(n)
out={}
for x in XS:
    out[x]=results[x]
json.dump(out,open('data/survival_heightstart.json','w'),indent=1)
print('wrote data/survival_heightstart.json')
# print table P*sqrt(n)
print('x | ' + ' | '.join(f'n={c}' for c in CH))
for x in XS:
    row=' | '.join(f'{p*math.sqrt(t):.4f}' for t,p in results[x])
    print(f'{x:5.2f} | {row}')
