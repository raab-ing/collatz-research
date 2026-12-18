import numpy as np, math, time, sys
# Exact DP for first ascending ladder height moments of S_t = j_t - t*rho.
# dist[j], j=0..Mt=floor(t*rho) alive (S_t<=0). Up-step prob rho, stay prob 1-rho.
# Crossing at t->t+1 only when M2==Mt: flux=rho*dist[Mt], h=(Mt+1)-(t+1)*rho.
rho=1.0/math.log2(3.0)
T=int(sys.argv[1]) if len(sys.argv)>1 else 400000
q_up=rho; q_stay=1-rho
dist=np.array([1.0])
S1=S2=M=0.0
ckpt={}
t0=time.time()
prev_Mt=0
for t in range(0,T):
    Mt=int(math.floor(t*rho))
    M2=int(math.floor((t+1)*rho))
    nd=np.zeros(M2+1)
    ms=min(M2,Mt)
    nd[:ms+1]+=q_stay*dist[:ms+1]
    mu=min(M2,Mt+1)
    nd[1:mu+1]+=q_up*dist[:mu]
    if M2==Mt:
        flux=q_up*dist[Mt]
        if flux>0:
            h=(Mt+1)-(t+1)*rho
            S1+=flux*h; S2+=flux*h*h; M+=flux
    dist=nd
    if (t+1) in (50000,100000,200000,400000,800000,1600000):
        ckpt[t+1]=(M,S1,S2,dist.sum())
        print('t=%d M=%.8f S1=%.8f S2=%.8f unabs=%.3e (%.0fs)'%(t+1,M,S1,S2,dist.sum(),time.time()-t0),flush=True)
print('FINAL T=%d: M=%.8f E[H]partial=%.8f E[H2]partial=%.8f'%(T,M,S1,S2))
print('unabsorbed=%.6e'%dist.sum())
np.savez('audit_mom.npz',ckpt_t=np.array(list(ckpt.keys())),
         ckpt=np.array([ckpt[k] for k in ckpt]),M=M,S1=S1,S2=S2)
