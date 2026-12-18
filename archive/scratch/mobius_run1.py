import math, numpy as np, time
from mobius_numba import compute_g, dp_checkpoints, ALPHA

m=200000
k=int(round(m*ALPHA))+4; L=k-1-3   # s=3 unclamped
g=compute_g(m,L)
H=int(4.0*math.sqrt(m*math.log(m))+150)
print('H=',H,'g unique',np.unique(g,return_counts=True))
xs=np.array([0.1,0.2,0.3,0.4,0.5,0.55,0.6,0.65,0.7,0.75,0.8,0.85,0.9,0.95,0.99])
tail_t=np.arange(0,41,dtype=np.float64)
t=time.time()
G,TAIL,MU,VV,chk=dp_checkpoints(m,g,H,xs,tail_t,2000,100000)
print('time',time.time()-t,'nchk',len(chk))
np.savez('mobius_run1.npz',G=G,TAIL=TAIL,MU=MU,VV=VV,xs=xs,tail_t=tail_t,chk=np.array(chk))
print('VV',VV[:3],VV[-3:])
print('MU range',MU.min(),MU.max())
