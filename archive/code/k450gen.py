# K=450 validation section for inverse-square law K-independence
import numpy as np, time
from event_cocycle import event_step, gap_of, ALPHA
RHO=2-ALPHA
K=450
th=(1/ALPHA)*0.5
C=np.zeros(K+1);Mc=np.zeros(K+1,dtype=complex)
C[0]=1.0;Mc[0]=1.0
t0=time.time()
for ev in range(120000):
    x=ALPHA*th;x=(x+RHO)%1.0;th=x/ALPHA
    g=gap_of(th)
    C,Mc=event_step(C,Mc,th,g,K)
    sc=C[0] if C[0]!=0 else 1.0
    C=C/sc;Mc=Mc/sc
print(f'burnin {time.time()-t0:.0f}s',flush=True)
xs=[];zs=[]
for ev in range(200000):
    x=ALPHA*th;x=(x+RHO)%1.0;th=x/ALPHA
    g=gap_of(th)
    C,Mc=event_step(C,Mc,th,g,K)
    sc=C[0] if C[0]!=0 else 1.0
    C=C/sc;Mc=Mc/sc
    xs.append(x);zs.append(Mc[0]/C[0])
np.savez('data/section-k450.npz',x=np.array(xs),z=np.array(zs))
print('saved data/section-k450.npz',flush=True)
